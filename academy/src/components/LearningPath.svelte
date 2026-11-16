<script lang="ts">
import { sections } from '../lib/course';
import { app, topicProgress, levelOf } from '../lib/store.svelte';
import { openTopic } from '../lib/nav.svelte';
let section = $state(sections[0].num);
const current = $derived(sections.find(s => s.num === section)!);
const level = $derived(levelOf(app.saved.xp));
const offsets = [0, 56, 80, 56, 0, -56, -80, -56];
</script>
<div class="lab-page path-page">
<header class="lab-hero"><div><p class="overline">KICHIK QADAMLAR · KATTA NATIJALAR</p><h1>Sizning oʻquv yoʻlingiz</h1><p>{level.level}-daraja · {level.rank} · {app.saved.xp} XP</p></div><img src="./mascots/flag.png" alt="Mirae bayroq bilan" /></header>
<label class="path-select">Boʻlim<select bind:value={section}>{#each sections as s}<option value={s.num}>{s.num} · {s.title}</option>{/each}</select></label>
<p class="lab-caption">Mavzularni tartib bilan oʻrganing. Istalgan darsni takrorlash uchun ochishingiz mumkin.</p>
<div class="path-layout"><div class="journey"><svg class="trail" viewBox={`0 0 440 ${current.topics.length * 136}`} aria-hidden="true"><path d={current.topics.map((_, i) => i === 0 ? `M ${220+offsets[i%8]} 42` : `C ${220+offsets[(i-1)%8]} ${i*136-10}, ${220+offsets[i%8]} ${i*136-10}, ${220+offsets[i%8]} ${i*136+42}`).join(' ')} /></svg>
{#each current.topics as t,i}{@const p = topicProgress(t.id)}<button class="level-node" class:complete={p.pct >= 1} style:transform={`translateX(${offsets[i%8]}px)`} onclick={() => openTopic(t.id)}><span class="level-orb">{#if p.read && p.pct < 1}<img src="./mascots/flag.png" alt="Oʻrganilmoqda" />{:else}{p.pct >= 1 ? '✓' : i+1}{/if}</span><strong>{t.title}</strong><small>{p.done}/{p.total} mashq {p.read ? '· Dars oʻqilgan' : ''}</small></button>{/each}
</div><aside class="path-overview insight-card"><p class="overline">BOʻLIM REJASI</p><h2>{current.title}</h2><p>{current.short}</p><p>{current.topics.filter(t=>app.saved.read[t.id]).length} / {current.topics.length} dars oʻqilgan</p>{#each current.topics as t}{@const p=topicProgress(t.id)}<button onclick={()=>openTopic(t.id)}><span class:read={p.read}>{p.read?'✓':t.id}</span><b>{t.title}</b><small>{Math.round(p.pct*100)}%</small></button>{/each}</aside></div></div>

<style>
.path-layout{display:grid;grid-template-columns:minmax(440px,1fr) minmax(18rem,1fr);gap:2rem;align-items:start}.path-overview{position:sticky;top:1rem}.path-overview h2{font-size:1.25rem}.path-overview p{color:var(--text-2);line-height:1.6}.path-overview button{width:100%;display:flex;align-items:center;gap:.7rem;padding:.8rem 0;background:none;border:0;border-top:1px solid var(--line);text-align:left;color:var(--text)}.path-overview button b{flex:1;font-size:.9rem}.path-overview button span{font-size:.8rem;color:var(--text-3);min-width:2rem}.path-overview button span.read{color:var(--turq)}.path-overview button small{color:var(--text-3)}@media(max-width:1150px){.path-layout{grid-template-columns:minmax(0,1fr)}.path-overview{position:static}}
</style>
