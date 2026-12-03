<script lang="ts">
import { allTopics, sections, practicePlan, type CodeEx } from '../lib/course';
import { app } from '../lib/store.svelte';
import { openTopic } from '../lib/nav.svelte';
import ExCode from './ExCode.svelte';
let { review = false }: { review?: boolean } = $props();
let search = $state(''), topic = $state(''), level = $state(''), status = $state('');
let page = $state(0), selected = $state<string | null>(null);
const bank = allTopics.flatMap(t => t.ex.filter((e): e is CodeEx => e.kind === 'prog' || e.kind === 'func').map(ex => ({ ex, topic: t })));
let cumulative = $state(false);
let newSets = $state(false);
let order = $state('easy');
const source = $derived(topic && cumulative ? practicePlan(topic) : bank);
const filtered = $derived(source.filter(x => (!newSets || x.ex.collection === 'practice30') && (!topic || cumulative || x.topic.id === topic) && (!level || x.ex.lv === Number(level)) && (!review || ((app.saved.attempts[x.ex.id] || 0) > 0 && !app.saved.solved[x.ex.id])) && (!status || (status === 'done' ? !!app.saved.solved[x.ex.id] : !app.saved.solved[x.ex.id])) && `${x.ex.title} ${x.topic.title} ${x.ex.prompt}`.toLocaleLowerCase().includes(search.toLocaleLowerCase())).sort((a,b) => order === 'easy' ? a.ex.lv-b.ex.lv : order === 'hard' ? b.ex.lv-a.ex.lv : 0));
const current = $derived(bank.find(x => x.ex.id === selected));
const visible = $derived(filtered.slice(page * 18, page * 18 + 18));
const done = $derived(bank.filter(x => app.saved.solved[x.ex.id]).length);
$effect(() => { search; topic; level; status; cumulative; order; newSets; page = 0; });
function next() { const index = filtered.findIndex(x => x.ex.id === selected); selected = filtered[index < 0 ? 0 : index + 1]?.ex.id ?? null; }
</script>
<div class="lab-page">
{#if current}
<header class="lab-toolbar"><button class="btn-ghost sm" onclick={() => selected = null}>← Masalalar</button><span>{current.topic.title}</span><button class="btn-ghost sm" onclick={() => openTopic(current.topic.id)}>Darsni ochish ↗</button></header>
<div class="lab-workspace">{#key current.ex.id}<ExCode ex={current.ex} onNext={next} />{/key}</div>
{:else}
<header class="lab-hero"><div><p class="overline">MIRAE ACADEMY · PYTHON AMALIYOTI</p><h1>{review ? 'Xatodan — mahoratga.' : 'Oʻqing. Yozing. Sinab koʻring.'}</h1><p>{review ? 'Urinib koʻrilgan, hali yechilmagan masalalarni mustahkamlang.' : 'Hayotiy masalalar, Python muharriri va darhol test natijasi. Barchasi bir joyda.'}</p><div class="lab-count"><span><b>{bank.length}</b> kod masalasi</span><span><b>{done}</b> yechilgan</span></div></div><img src="./mascots/coder.png" alt="Mirae kod yozmoqda" /></header>
<div class="lab-filters">
<label>Qidiruv<input type="search" bind:value={search} placeholder="Masala yoki mavzu…" /></label>
<label>Mavzu<select bind:value={topic}><option value="">Barcha mavzular</option>{#each sections as s}<optgroup label={s.title}>{#each s.topics as t}<option value={t.id}>{t.id} · {t.title}</option>{/each}</optgroup>{/each}</select></label>
<label>Qiyinlik<select bind:value={level}><option value="">Barchasi</option><option value="1">Oson</option><option value="2">Oʻrta</option><option value="3">Qiyin</option></select></label>
<label>Tartib<select bind:value={order}><option value="easy">Osondan qiyinga</option><option value="hard">Qiyindan osonga</option><option value="lesson">Dars tartibida</option></select></label>
<label>Holat<select bind:value={status}><option value="">Barchasi</option><option value="todo">Yechilmagan</option><option value="done">Yechilgan</option></select></label>
</div>
<label class="lab-caption"><input type="checkbox" bind:checked={newSets} /> Yangi 30 talik toʻplamlar · har birida 10 oson, 10 oʻrta, 10 qiyin</label>
{#if topic}<label class="lab-caption"><input type="checkbox" bind:checked={cumulative} /> Joriy mavzu + oldingi mavzulardan takrorlash (50 tagacha)</label>{/if}
<p class="lab-caption" aria-live="polite">{filtered.length} masala topildi · Natijalar shu qurilmada saqlanadi</p>
<div class="problem-list">{#each visible as x}<button class="problem-row" onclick={() => selected = x.ex.id}><span class="problem-check" class:solved={!!app.saved.solved[x.ex.id]}>{app.saved.solved[x.ex.id] ? '✓' : '⌘'}</span><span class="problem-title"><b>{x.ex.title}</b><small>{x.topic.id} · {x.topic.title}</small></span><span class="difficulty d{x.ex.lv}">{['', 'Oson', 'Oʻrta', 'Qiyin'][x.ex.lv]}</span><span class="problem-tests">{x.ex.tests.length} test</span><span aria-hidden="true">↗</span></button>{:else}<div class="lab-empty"><img src="./mascots/flag.png" alt="" /><h2>{review ? 'Hozircha takrorlashga masala yoʻq' : 'Masala topilmadi'}</h2><p>{review ? 'Mashqlardagi muvaffaqiyatsiz urinishlar shu yerda paydo boʻladi.' : 'Qidiruv yoki filtrlarni oʻzgartiring.'}</p></div>{/each}</div>
<footer class="lab-pagination"><button class="btn-ghost sm" disabled={page === 0} onclick={() => page--}>← Oldingi</button><span>{page + 1} / {Math.max(1, Math.ceil(filtered.length / 18))}</span><button class="btn-ghost sm" disabled={(page + 1) * 18 >= filtered.length} onclick={() => page++}>Keyingi →</button></footer>
{/if}
</div>

<style>
  .lab-hero > div { min-width: 0; }
  .lab-count { flex-wrap: wrap; column-gap: 1rem; }
  .lab-count > span { overflow-wrap: anywhere; }
  .lab-pagination { flex-wrap: wrap; }
  @container (max-width: 40rem) {
    .lab-hero { flex-wrap: wrap; }
    .lab-hero img { display: none; }
    .lab-hero > div { width: 100%; }
  }
</style>
