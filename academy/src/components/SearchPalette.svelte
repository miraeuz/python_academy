<script lang="ts">
  import { onMount } from 'svelte';
  import { allTopics, sectionOf, plain, exTitle, KIND_LABEL } from '../lib/course';
  import { topicProgress } from '../lib/store.svelte';
  import { openTopic, go } from '../lib/nav.svelte';

  let { onClose }: { onClose: () => void } = $props();
  let q = $state('');
  let sel = $state(0);
  let input: HTMLInputElement;
  let dialog: HTMLDialogElement;
  onMount(() => {
    const opener = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    dialog.showModal(); // Native modal semantics make the rest of the app inert.
    input.focus();
    return () => { dialog.close(); if (opener?.isConnected) opener.focus(); };
  });

  function containFocus(e: KeyboardEvent) {
    if (e.key !== 'Tab') return;
    const controls = Array.from(dialog.querySelectorAll<HTMLElement>('input, button:not(:disabled), [tabindex="0"]'));
    const first = controls[0], last = controls[controls.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last?.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first?.focus(); }
  }

  const norm = (s: string) => s.toLowerCase().replace(/[ʻʼ'`‘’]/g, '');
  // Search titles, summaries and the lesson text (headings and paragraphs).
  const index = allTopics.map((t) => ({
    t,
    head: norm(`${t.id} ${t.title} ${t.short}`),
    body: norm(t.blocks.map((b) => (b.t === 'h' ? b.text : b.t === 'p' || b.t === 'tip' || b.t === 'warn' ? plain(b.html) : b.t === 'code' ? b.code : '')).join(' ')),
  }));
  // Coding tasks and online problems are searchable by their titles too.
  const exIndex = allTopics.flatMap((t) =>
    t.ex.map((e, i) => ({ t, i, e, key: e.kind === 'quiz' ? '' : norm(exTitle(e)) })).filter((x) => x.key),
  );
  const pages = [
    { label: '🏠 Bosh sahifa', run: () => go({ name: 'home' }) },
    { label: '⌨ Kod maydoni', run: () => go({ name: 'playground' }) },
    { label: '⚙ Sozlamalar', run: () => go({ name: 'settings' }) },
  ];

  type Hit = { t: (typeof allTopics)[number]; where: string; ex?: number; kind?: string };
  const results = $derived.by((): Hit[] => {
    const s = norm(q.trim());
    if (!s) return index.slice(0, 8).map((x) => ({ t: x.t, where: '' }));
    const words = s.split(/\s+/);
    return index
      .map((x) => {
        const inHead = words.every((w) => x.head.includes(w));
        const inBody = !inHead && words.every((w) => x.head.includes(w) || x.body.includes(w));
        return { x, score: inHead ? 2 : inBody ? 1 : 0 };
      })
      .filter((r) => r.score)
      .sort((a, b) => b.score - a.score)
      .slice(0, 10)
      .map((r): Hit => ({ t: r.x.t, where: r.score === 1 ? 'dars matnida' : '' }))
      .concat(
        exIndex
          .filter((x) => words.every((w) => x.key.includes(w)))
          .slice(0, 6)
          .map((x) => ({ t: x.t, ex: x.i, where: exTitle(x.e), kind: KIND_LABEL[x.e.kind] })),
      )
      .slice(0, 14);
  });
  $effect(() => { void q; sel = 0; });

  function choose(i: number) {
    const r = results[i];
    if (!r) return;
    onClose();
    if (r.ex !== undefined) openTopic(r.t.id, 'mashq', r.ex);
    else openTopic(r.t.id);
  }

  function onKey(e: KeyboardEvent) {
    if (e.key === 'ArrowDown') { sel = Math.min(results.length - 1, sel + 1); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); e.preventDefault(); }
    else if (e.key === 'Enter') choose(sel);
  }
</script>

<!-- svelte-ignore a11y_click_events_have_key_events -->
<!-- svelte-ignore a11y_no_static_element_interactions -->
<dialog class="scrim" bind:this={dialog} aria-label="Qidiruv" onkeydown={containFocus} oncancel={(e) => { e.preventDefault(); onClose(); }} onclick={(e) => e.target === e.currentTarget && onClose()}>
  <div class="pal">
    <div class="in">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" /><path d="m16 16 4.5 4.5" /></svg>
      <input bind:this={input} bind:value={q} aria-label="Mavzu yoki mashqni qidirish" onkeydown={onKey} placeholder="Mavzu, tushuncha yoki mashq: lugʻat, try, slugify, JSON…" />
      <button class="close" aria-label="Qidiruvni yopish" onclick={onClose}>Esc</button>
    </div>
    {#if !q.trim()}
      <div class="pages">{#each pages as p}<button onclick={() => { onClose(); p.run(); }}>{p.label}</button>{/each}</div>
    {/if}
    <ul>
      {#each results as r, i}
        {@const s = sectionOf(r.t.id)}
        {@const p = topicProgress(r.t.id)}
        <li>
          <button class:on={i === sel} onmouseenter={() => (sel = i)} onclick={() => choose(i)}>
            {#if r.ex !== undefined}
              <span class="id ex">{r.ex + 1}</span>
              <span class="tx"><b>{r.where}</b><small>{r.kind} · {r.t.id} {r.t.title}</small></span>
              <span class="pr tag">mashq</span>
            {:else}
              <span class="id">{r.t.id}</span>
              <span class="tx"><b>{r.t.title}</b><small>{s.emoji} {s.title}{r.where ? ` · ${r.where}` : ''}</small></span>
              <span class="pr">{p.done}/{p.total}</span>
            {/if}
          </button>
        </li>
      {:else}
        <li class="none">Hech narsa topilmadi</li>
      {/each}
    </ul>
  </div>
</dialog>

<style>
  .scrim { position: fixed; inset: 0; margin: 0; border: 0; width: 100%; max-width: none; height: 100%; max-height: none; color: var(--text); background: transparent; padding: min(12vh, 4rem) 0 1rem; overflow-y: auto; }
  .scrim[open] { display: grid; justify-items: center; align-items: start; }
  .scrim::backdrop { background: var(--scrim); backdrop-filter: blur(6px); }
  .close { flex-shrink: 0; min-width: 24px; min-height: 24px; padding: .3rem; border: 1px solid var(--line); border-radius: .4rem; background: var(--bg); color: var(--text-2); }

  @keyframes fade { from { opacity: 0; } }
  .pal { width: min(40rem, 92vw); border-radius: var(--r-l); background: var(--surface); border: 1px solid var(--line-2); box-shadow: 0 2rem 5rem rgb(0 0 0 / 0.5); max-height: calc(100dvh - min(12vh, 4rem) - 1rem); display: flex; flex-direction: column; overflow: hidden; animation: drop 0.2s cubic-bezier(0.2, 1, 0.3, 1); }
  @keyframes drop { from { transform: translateY(-0.8rem); opacity: 0; } }
  .in { display: flex; align-items: center; gap: 0.7rem; padding: 0.9rem 1.1rem; border-bottom: 1px solid var(--line); }
  .in svg { flex-shrink: 0; width: 1.2rem; height: 1.2rem; fill: none; stroke: var(--text-3); stroke-width: 2; stroke-linecap: round; }
  .in input { flex: 1; min-width: 0; border: 0; background: none; font-size: 1.08rem; }
  .in input:focus { outline: none; }
  .pages { display: flex; gap: 0.4rem; padding: 0.7rem 1rem 0; flex-wrap: wrap; }
  .pages button { padding: 0.35rem 0.75rem; border-radius: 2rem; border: 1px solid var(--line); background: var(--bg-2); font-size: 0.85rem; color: var(--text-2); }
  .pages button:hover { border-color: var(--lapis); color: var(--text); }
  ul { list-style: none; margin: 0; padding: 0.5rem; min-height: 0; overflow: auto; overscroll-behavior: contain; }
  li button { width: 100%; display: flex; align-items: center; gap: 0.9rem; padding: 0.6rem 0.8rem; border-radius: var(--r-s); border: 0; background: none; text-align: left; }
  li button.on { background: rgb(74 116 255 / 0.16); }
  .id { flex-shrink: 0; font: 0.8rem var(--mono); color: var(--text-3); width: 2.6rem; }
  .tx { flex: 1; min-width: 0; display: grid; overflow-wrap: anywhere; }
  .tx b { font-weight: 600; }
  .tx small { color: var(--text-3); font-size: 0.8rem; }
  .pr { font-size: 0.78rem; color: var(--text-3); font-variant-numeric: tabular-nums; }
  .id.ex { color: var(--gold); }
  .pr.tag { padding: 0.1rem 0.5rem; border-radius: 1rem; background: rgb(247 189 70 / 0.12); color: var(--gold); }
  .none { padding: 1.5rem; text-align: center; color: var(--text-3); }
  @media(prefers-reduced-motion:reduce) { .pal { animation: none; } }
</style>
