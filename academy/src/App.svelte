<script lang="ts">
  import { onMount } from 'svelte';
  import { app, save, toast, setTheme } from './lib/store.svelte';
  import { nav } from './lib/nav.svelte';
  import { warmUp } from './lib/python.svelte';
  import Gate from './components/Gate.svelte';
  import Sidebar from './components/Sidebar.svelte';
  import PracticeHub from './components/PracticeHub.svelte';
  import LearningPath from './components/LearningPath.svelte';
  import Progress from './components/Progress.svelte';
  import Notebook from './components/Notebook.svelte';
  import Library from './components/Library.svelte';
  import Home from './components/Home.svelte';
  import Topic from './components/Topic.svelte';
  import Playground from './components/Playground.svelte';
  import Settings from './components/Settings.svelte';
  import SearchPalette from './components/SearchPalette.svelte';
  import Toast from './components/Toast.svelte';
  import BrandMark from './components/BrandMark.svelte';

  setTheme(app.saved.theme);
  $effect(() => { document.documentElement.style.fontSize = `${16 * Math.min(175, Math.max(50, app.saved.zoom || 100)) / 100}px`; });

  let phase = $state<'boot' | 'gate' | 'app'>('boot');
  let search = $state(false);

  onMount(() => {
    if (matchMedia('(max-width: 48rem)').matches) app.saved.sideCollapsed = true;
    boot();
    const media = matchMedia('(prefers-color-scheme: dark)');
    const updateTheme = () => { if (app.saved.theme === 'system') setTheme('system'); };
    media.addEventListener('change', updateTheme);
    return () => media.removeEventListener('change', updateTheme);
  });

  function boot() {
    phase = app.saved.name ? 'app' : 'gate';
    if (phase === 'app') startPython();
  }

  function startPython() {
    // Load Python in the background so the first "Run" is instant.
    setTimeout(() => warmUp().catch(() => {}), 600);
  }

  function toggleSide() {
    app.saved.sideCollapsed = !app.saved.sideCollapsed;
    save();
  }

  function onKey(e: KeyboardEvent) {
    if (!(e.ctrlKey || e.metaKey) || phase !== 'app') return;
    const k = e.key.toLowerCase();
    if (k === 'k') {
      e.preventDefault();
      search = !search;
    } else if (k === 'b' && !(e.target as HTMLElement)?.closest?.('.cm-editor, input, textarea')) {
      e.preventDefault();
      toggleSide();
    }
  }
</script>

<svelte:window onkeydown={onKey} />

{#if phase === 'boot'}
  <div class="boot"><BrandMark size="4rem" glow /></div>
{:else if phase === 'gate'}
  <Gate status={null} onDone={() => {
    phase = 'app';
    startPython();
  }} />
{:else}
  <div class="shell" class:collapsed={app.saved.sideCollapsed}>
    {#if app.saved.sideCollapsed}
      <button class="reopen" onclick={toggleSide} title="Yon panelni ochish (Ctrl+B)" aria-label="Yon panelni ochish">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16" /></svg>
      </button>
    {:else}
      <Sidebar onSearch={() => (search = true)} onCollapse={toggleSide} />
    {/if}
    <main>
      {#if nav.route.name === 'home'}
        <Home />
      {:else if nav.route.name === 'practice' || nav.route.name === 'review'}
        {#key nav.route.name}<PracticeHub review={nav.route.name === 'review'} />{/key}
      {:else if nav.route.name === 'library'}
        <Library />
      {:else if nav.route.name === 'progress'}
        <Progress />
      {:else if nav.route.name === 'notebook'}
        <Notebook />
      {:else if nav.route.name === 'path'}
        <LearningPath />
      {:else if nav.route.name === 'topic'}
        <Topic id={nav.route.id} tab={nav.route.tab} ex={nav.route.ex} />
      {:else if nav.route.name === 'playground'}
        <Playground />
      {:else if nav.route.name === 'settings'}
        <Settings />
      {/if}
    </main>
  </div>
  {#if search}<SearchPalette onClose={() => (search = false)} />{/if}
  <Toast />
{/if}

<style>
  .boot { position: fixed; inset: 0; display: grid; place-items: center; background: var(--bg); animation: breathe 1.4s ease-in-out infinite; }
  @keyframes breathe { 50% { opacity: 0.6; transform: scale(0.97); } }
  .shell { display: grid; grid-template-columns: var(--side) minmax(0, 1fr); height: 100vh; }
  .shell.collapsed { grid-template-columns: minmax(0, 1fr); }
  .shell.collapsed main {padding-top:3.5rem;box-sizing:border-box}
  @media(max-width:48rem){.shell:not(.collapsed){grid-template-columns:minmax(0,1fr)}.shell:not(.collapsed) main{display:none}}
  .reopen {
    position: fixed; z-index: 20; top: 0.9rem; left: 0.9rem; width: max(24px, 2.5rem); height: max(24px, 2.5rem); display: grid; place-items: center;
    border-radius: 0.75rem; border: 1px solid var(--line); background: color-mix(in srgb, var(--surface) 88%, transparent);
    backdrop-filter: blur(8px); color: var(--text-2); box-shadow: 0 0.5rem 1.4rem rgb(0 0 0 / 0.2);
  }
  .reopen:hover { color: var(--text); border-color: var(--lapis); }
  .reopen svg { width: 1.2rem; height: 1.2rem; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; }
  main {
    height: 100vh; overflow-y: auto; overflow-x: hidden;
    background:
      radial-gradient(60rem 30rem at 85% -10%, rgb(74 116 255 / 0.12), transparent 60%),
      radial-gradient(40rem 25rem at 0% 110%, rgb(57 220 200 / 0.06), transparent 60%),
      var(--bg);
  }
</style>
