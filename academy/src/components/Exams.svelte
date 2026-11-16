<script lang="ts">
  import { recordExam } from '../lib/store.svelte';
  import { go } from '../lib/nav.svelte';
  let { section }: { section: 2 | 3 } = $props();
  $effect(() => { localStorage.setItem('academy:last-exam-section', String(section)); });
  let frame = $state<HTMLIFrameElement>();
  function completed(event: MessageEvent) {
    if (event.source !== frame?.contentWindow) return;
    const result = event.data;
    if (result?.type !== 'academy:exam-result' || result.section !== section) return;
    if (!Number.isFinite(result.percent) || result.percent < 0 || result.percent > 100) return;
    recordExam('section-' + section, result.percent, result.percent >= 60);
  }
</script>

<svelte:window onmessage={completed} />
<nav aria-label="Imtihon bo‘limlari">
  {#each [2, 3] as number}
    <button aria-pressed={number === section} onclick={() => number !== section && go({name:'exams',section:number === 3 ? 3 : 2})}>{number}-bo‘lim</button>
  {/each}
</nav>
{#key section}<iframe bind:this={frame} title={section+'-bo‘lim imtihoni va namuna imtihon'} src={'./exam.html?section='+section}></iframe>{/key}

<style>
  nav {display:flex;gap:.5rem;padding:.5rem 1rem}
  button {padding:.5rem 1rem;border-radius:.75rem;background:var(--surface);color:var(--text);border:1px solid var(--line)}
  button[aria-pressed=true] {font-weight:700;border-color:currentColor}
  iframe { display: block; width: 100%; height: calc(100% - 3.4rem); min-height: 60dvh; border: 0; }
</style>
