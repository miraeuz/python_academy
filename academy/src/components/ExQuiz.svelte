<script lang="ts">
  import { tick, untrack } from 'svelte';
  import { quizOption, hasWhitespaceChoices } from '../lib/quiz-format';
  import type { QuizEx } from '../lib/course';
  import { xpFor } from '../lib/course';
  import { app, markSolved, addAttempt, setDraft, toast } from '../lib/store.svelte';
  import { modeOf, MODE_LABEL, emptyResponse, readQuizDraft, correctResponse, readyToCheck, gradeQuiz } from '../lib/quiz-engine';
  import CodeEditor from './CodeEditor.svelte';

  let { ex, onNext }: { ex: QuizEx; onNext?: () => void } = $props();
  const mode = $derived(modeOf(ex));
  // Parent keys the component by exercise ID; drafts survive navigation and reload.
  let response = $state(untrack(() => readQuizDraft(ex, app.saved.drafts[`quiz:${ex.id}`])));
  let retry = $state(false);
  let feedback = $state<'idle' | 'wrong' | 'correct'>('idle');
  let lastChecked = $state('');
  let orderMessage = $state('');
  const solved = $derived((!!app.saved.solved[ex.id] && !retry) || feedback === 'correct');
  const shown = $derived(solved && feedback !== 'correct' ? correctResponse(ex) : response);
  const options = $derived(mode === 'true_false' ? ['Rost', 'Yolgʻon'] : ex.options);
  const L = ['A', 'B', 'C', 'D', 'E'];
  const instruction = $derived(mode === 'multiple' ? 'Barcha toʻgʻri javoblarni belgilang. Toʻliq moslik talab qilinadi.'
    : mode === 'output' ? 'Katta-kichik harf, boʻsh joy va qatorlarga eʼtibor bering.'
    : mode === 'input' ? 'Javobni qisqa yozing. Python nomlarida harf registri muhim.'
    : mode === 'order' ? 'Qatorlarni ↑ va ↓ bilan suring. Klaviatura va sensor ekranda ham ishlaydi.'
    : 'Javobni tanlang, keyin tekshiring.');

  function changed() {
    feedback = 'idle';
    setDraft(`quiz:${ex.id}`, JSON.stringify({ v: 1, mode, response }));
  }
  function pick(i: number) {
    if (solved) return;
    response.selected = mode === 'multiple'
      ? response.selected.includes(i) ? response.selected.filter(n => n !== i) : [...response.selected, i]
      : [i];
    changed();
  }
  async function move(index: number, delta: number) {
    if (solved || index + delta < 0 || index + delta >= response.order.length) return;
    const order = [...response.order];
    const item = order[index];
    [order[index], order[index + delta]] = [order[index + delta], order[index]];
    response.order = order;
    orderMessage = `${index + 1}-qator ${index + delta + 1}-oʻringa koʻchirildi.`;
    changed();
    await tick();
    const target = document.getElementById(`order-${ex.id}-${item}`);
    const buttons = target?.querySelectorAll<HTMLButtonElement>('button');
    const preferred = buttons?.[delta < 0 ? 0 : 1];
    (preferred?.disabled ? Array.from(buttons ?? []).find(b => !b.disabled) : preferred)?.focus();
  }
  function check() {
    if (solved || !readyToCheck(ex, response)) return;
    const signature = JSON.stringify(response);
    if (signature === lastChecked) { feedback = 'wrong'; return; }
    lastChecked = signature;
    if (gradeQuiz(ex, response)) {
      feedback = 'correct';
      const xp = markSolved(ex);
      if (xp) toast('Toʻgʻri! Bilimingiz mustahkamlandi.', { xp, tone: 'ok' });
    } else {
      feedback = 'wrong';
      addAttempt(ex.id);
    }
  }
  function restart() {
    retry = true;
    response = emptyResponse(ex);
    lastChecked = '';
    changed();
  }
  function onKey(e: KeyboardEvent) {
    const target = e.target as HTMLElement;
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter' && target.closest('div.quiz')) { e.preventDefault(); check(); return; }
    if (target.closest('input, textarea, button, select, [contenteditable], .cm-editor') || e.ctrlKey || e.metaKey || e.altKey || e.repeat) return;
    const n = Number(e.key);
    if (['single', 'multiple', 'true_false'].includes(mode) && n >= 1 && n <= options.length) pick(n - 1);
  }
</script>

<svelte:window onkeydown={onKey} />
<div class="quiz" class:pair-mode={mode === 'multiple'} data-mode={mode}>
  <div class="question-panel">
    <div class="eyebrow"><span>{MODE_LABEL[mode]}</span><span class="reward">+{xpFor(ex)} XP</span></div>
    <h3 class="q" id={`question-${ex.id}`}>{@html ex.prompt ?? ex.q}</h3>
    {#if ex.code}<div class="code"><CodeEditor value={ex.code} readonly minLines={1} maxHeight="24rem" /></div>{/if}
    {#if mode === 'true_false' || mode === 'order'}
      <div class="expected"><span>{mode === 'order' ? 'Kutilgan natija' : 'Tekshiriladigan natija'}</span><pre>{(mode === 'order' ? ex.targetOutput : ex.statement) || '(boʻsh natija)'}</pre></div>
    {/if}
  </div>
  <div class="answer-panel">
    <p class="instruction" id={`instructions-${ex.id}`}>{instruction}</p>
    {#if mode === 'input' || mode === 'output'}
      <label class="response-label" for={`answer-${ex.id}`}>Sizning javobingiz</label>
      {#if mode === 'output'}
        <textarea id={`answer-${ex.id}`} class="written" value={shown.text} oninput={e => { response.text = e.currentTarget.value; changed(); }} disabled={solved} rows={5} spellcheck={false} autocapitalize="off" autocomplete="off" maxlength={20000} aria-describedby={`instructions-${ex.id}`} placeholder="Natijani shu yerga yozing…"></textarea>
      {:else}
        <input id={`answer-${ex.id}`} class="written" value={shown.text} oninput={e => { response.text = e.currentTarget.value; changed(); }} disabled={solved} spellcheck={false} autocapitalize="off" autocomplete="off" maxlength={20000} aria-describedby={`instructions-${ex.id}`} placeholder="Javobingiz…" />
      {/if}
    {:else if mode === 'order'}
      <ol class="order-list" aria-label="Kod qatorlari">
        {#each shown.order as item, i (item)}
          <li id={`order-${ex.id}-${item}`}><span class="line-number">{i + 1}</span><pre>{ex.items?.[item]}</pre>
            <div class="order-controls"><button disabled={solved || i === 0} onclick={() => move(i, -1)} aria-label={`${i + 1}-qatorni yuqoriga`}>↑</button><button disabled={solved || i === shown.order.length - 1} onclick={() => move(i, 1)} aria-label={`${i + 1}-qatorni pastga`}>↓</button></div>
          </li>
        {/each}
      </ol>
      <span class="sr-only" role="status">{orderMessage}</span>
    {:else}
      {#if mode !== 'multiple' && hasWhitespaceChoices(options)}<small>␠ — boʻsh joy · ↵ — yangi satr · ⇥ — tab</small>{/if}
      <div class="opts" class:mono={ex.mono} class:binary={mode === 'true_false'} role="group" aria-labelledby={`question-${ex.id}`}>
        {#each options as option, i}
          {@const selected = shown.selected.includes(i)}
          <button class="opt" class:selected class:right={solved && selected} disabled={solved} aria-pressed={selected} onclick={() => pick(i)}>
            <span class="k" class:checkbox={mode === 'multiple'}>{solved && selected ? '✓' : mode === 'multiple' ? selected ? '✓' : '' : L[i]}</span>
            {#if ex.pairs?.[i] && mode === 'multiple'}
              <span class="pair"><span>{ex.pairs[i].title}</span>{#if ex.pairs[i].code}<code>{ex.pairs[i].code}</code>{/if}<span class="pair-value">Berilgan javob: <strong>{ex.pairs[i].value || '(boʻsh natija)'}</strong></span>{#if solved && !ex.pairs[i].correct}<span class="correction">Toʻgʻri javob: {ex.pairs[i].correctValue || '(boʻsh natija)'}</span>{/if}</span>
            {:else}<span class="t">{quizOption(option, options)}</span>{/if}
          </button>
        {/each}
      </div>
    {/if}
    {#if !solved}
      <div class="check-row"><button class="btn-primary check" onclick={check} disabled={!readyToCheck(ex, response)}>Tekshirish</button><small>Ctrl / ⌘ + Enter<br/>Javob avtomatik saqlanadi</small></div>
    {/if}
  </div>
  {#if solved}
    <div class="verdict ok" role="status"><div><b>✓ Toʻgʻri javob</b>{#if mode === 'true_false' && !ex.truth}<p>Haqiqiy natija:</p><pre>{ex.options[ex.answer] || '(boʻsh natija)'}</pre>{/if}{#if ex.why}<p>{@html ex.why}</p>{:else if ex.code}<p>Natijani kodni qatorma-qator bajarib tekshirishingiz mumkin.</p>{/if}</div><div class="verdict-actions"><button class="btn-ghost" onclick={restart}>Qayta mashq</button>{#if onNext}<button class="btn-primary" onclick={onNext}>Keyingisi →</button>{/if}</div></div>
  {:else if feedback === 'wrong'}
    <div class="verdict no" role="status"><div><b>↻ Hali toʻgʻri emas. Yana urinib koʻring.</b><p>{mode === 'multiple' ? 'Barcha toʻgʻri javoblar tanlanganini va ortiqcha javob belgilanmaganini tekshiring.' : mode === 'output' ? 'Qiymatlar, harflar, boʻsh joylar va qatorlar tartibini tekshiring.' : mode === 'order' ? 'Har bir qator bajarilganda oʻzgaruvchilar qanday qiymat olishini kuzating.' : 'Darsdagi qoida va misolga qaytib, javobingizni tekshiring.'}</p></div></div>
  {/if}
</div>

<style>
  .quiz { display:grid;gap:1.5rem;min-width:0; }
  .question-panel,.answer-panel {min-width:0;display:grid;gap:1rem;align-content:start}
  .eyebrow {display:flex;align-items:center;justify-content:space-between;gap:1rem;color:var(--lapis);font-size:.78rem;font-weight:700;letter-spacing:.025em}
  .reward {color:var(--text-3);font-variant-numeric:tabular-nums;white-space:nowrap}
  .q {margin:0;font-size:clamp(1.1rem,1.5vw,1.35rem);line-height:1.55;font-weight:650}
  .q :global(code) {font-family:var(--mono);font-size:.88em;color:var(--lapis);background:var(--surface-2);padding:.1em .3em;border-radius:.3rem}
  .code {border:1px solid var(--code-line);border-radius:var(--r-m);overflow:hidden;min-width:0}
  .instruction {margin:0;color:var(--text-2);font-size:.9rem;line-height:1.6}
  .expected {border:1px solid var(--line);background:var(--surface);padding:1rem;border-radius:var(--r-m);min-width:0}
  .expected span,.response-label {font-size:.78rem;font-weight:600;color:var(--text-2)}
  pre {font-family:var(--mono);white-space:pre-wrap;overflow-wrap:anywhere;margin:.5rem 0 0;font-size:.92rem;line-height:1.6}
  .written {box-sizing:border-box;width:100%;min-width:0;resize:vertical;border:1px solid var(--line-2);border-radius:.8rem;padding:1rem;color:var(--text);background:var(--surface);font:1rem/1.65 var(--mono);tab-size:4}
  .written:focus-visible {outline:3px solid var(--lapis);outline-offset:2px;border-color:var(--lapis)}
  .opts {display:grid;gap:.65rem;min-width:0}
  .binary {grid-template-columns:repeat(2,minmax(0,1fr))}
  .opt {display:flex;align-items:flex-start;gap:.8rem;text-align:left;border:1px solid var(--line-2);background:var(--surface);border-radius:.85rem;min-width:0;min-height:3.4rem;padding:.85rem 1rem;transition:background .16s,border-color .16s,box-shadow .16s}
  .opt:hover:not(:disabled) {border-color:var(--lapis);background:var(--surface-2)}
  .opt.selected {border-color:var(--lapis);box-shadow:inset 0 0 0 1px var(--lapis);background:color-mix(in srgb,var(--lapis) 9%,var(--surface))}
  .opt:disabled {cursor:default;opacity:1}
  .k {flex:none;display:grid;place-items:center;width:1.7rem;height:1.7rem;background:var(--surface-2);border:1px solid var(--line-2);border-radius:50%;font-size:.78rem;font-weight:700;color:var(--text-2)}
  .k.checkbox {border-radius:.4rem}
  .selected .k {background:var(--lapis);border-color:var(--lapis);color:white}
  :global([data-theme='dark']) .selected .k {color:#211236}
  .opt.right {border-color:var(--turq);box-shadow:none;background:var(--ok-bg)}
  .opt.right .k {background:var(--turq);border-color:var(--turq);color:var(--turq-ink)}
  .t {min-width:0;overflow-wrap:anywhere;white-space:pre-wrap;line-height:1.5}
  .mono .t {font-family:var(--mono);font-size:.92rem}
  .pair {display:grid;gap:.65rem;min-width:0;font-size:.9rem;line-height:1.5;overflow-wrap:anywhere}
  .pair code {font: .85rem/1.6 var(--mono);white-space:pre-wrap;background:var(--bg-2);padding:.6rem;border-radius:.5rem;overflow-wrap:anywhere}
  .correction {font-size:.85rem;color:var(--turq);white-space:pre-wrap}
  .pair-value {color:var(--text-2);font-size:.85rem}.pair-value strong {font-weight:600;white-space:pre-wrap;color:var(--text)}
  .order-list {list-style:none;display:grid;gap:.6rem;margin:0;padding:0}
  .order-list li {display:flex;gap:.75rem;align-items:center;padding:.6rem .7rem;border:1px solid var(--line-2);border-radius:.8rem;background:var(--surface);min-width:0}
  .line-number {font-size:.78rem;color:var(--text-3);min-width:1rem}
  .order-list pre {flex:1;min-width:0;margin:0;font-size:.85rem}
  .order-controls {display:flex;gap:.2rem;flex:none}
  .order-controls button {width:2.75rem;height:2.75rem;border-radius:.5rem;border:1px solid var(--line);background:var(--surface-2)}
  .order-controls button:disabled {opacity:.35}
  .check-row {display:flex;gap:1rem;align-items:center;flex-wrap:wrap;padding-top:.4rem}
  .check-row small {font-size:.72rem;color:var(--text-3);line-height:1.65}
  .check {display:flex;align-items:center;gap:2rem;min-width:9rem;justify-content:space-between}.check:disabled{opacity:.45;cursor:not-allowed}
  .verdict {display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:1rem 1.2rem;border-radius:var(--r-m);flex-wrap:wrap}
  .verdict>div:first-child {flex:1;min-width:min(100%,15rem)}
  .verdict p {margin:.4rem 0 0;color:var(--text-2);font-size:.9rem;line-height:1.65}
  .verdict.ok {background:var(--ok-bg);border:1px solid color-mix(in srgb,var(--turq) 35%,transparent)}
  .verdict.no {background:var(--rose-bg);border:1px solid color-mix(in srgb,var(--rose) 35%,transparent)}
  .verdict-actions {display:flex;gap:.6rem;flex-wrap:wrap}
  .sr-only {position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
  @media(min-width:85rem){.quiz{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:2rem}.verdict{grid-column:1/-1}.answer-panel{border-left:1px solid var(--line);padding-left:2rem}}
  .quiz.pair-mode {grid-template-columns:minmax(0,1fr);gap:1.2rem}
  .pair-mode .answer-panel {border-left:0;padding-left:0}
  .pair-mode .opts {grid-template-columns:repeat(auto-fit,minmax(min(100%,24rem),1fr));align-items:stretch}
  @media(max-width:30rem){.order-controls{flex-direction:column}.check{flex:1}.check-row small{flex:1}}
  @media(prefers-reduced-motion:reduce){.opt{transition:none}}
</style>
