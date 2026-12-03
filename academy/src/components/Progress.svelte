<script lang="ts">
import { allTopics, sections } from '../lib/course';
import { app, streak, today } from '../lib/store.svelte';
import { go, openTopic } from '../lib/nav.svelte';
const coding = allTopics.flatMap(t=>t.ex.filter(e=>e.kind==='func'||e.kind==='prog'));
const solved=$derived(coding.filter(e=>app.saved.solved[e.id]).length);
const pending=$derived(coding.filter(e=>app.saved.attempts[e.id]&&!app.saved.solved[e.id]).length);
const days=Array.from({length:14},(_,i)=>{const d=new Date();d.setDate(d.getDate()-13+i);return {key:today(d),label:`${d.getDate()}/${d.getMonth()+1}`};});
const rows=$derived(sections.map(s=>{const ex=s.topics.flatMap(t=>t.ex.filter(e=>e.kind==='prog'||e.kind==='func'));return {s,total:ex.length,done:ex.filter(e=>app.saved.solved[e.id]).length};}));
</script>
<div class="insight-page">
<header><p class="overline">MIRAE ACADEMY · OʻSISH</p><h1>Har bir yechim — oldinga qadam.</h1><p>Kod mashqlari natijasi. Dars oʻqilishi va tashqi havolalar alohida hisoblanadi.</p></header>
<div class="metric-grid"><article><small>Yechilgan kod masalalari</small><strong>{solved}<span> / {coding.length}</span></strong></article><article><small>Takrorlash kerak</small><strong>{pending}</strong><button class="btn-ghost sm" onclick={()=>go({name:'review'})}>Mashqlarga qaytish →</button></article><article><small>Faol kunlar seriyasi</small><strong>{streak()} <span>kun</span></strong></article></div>
<section class="insight-card"><h2>Oxirgi 14 kun</h2><p>Kunlik olingan XP. Bu vaqt yoki yechilgan masalalar soni emas.</p><div class="activity-grid">{#each days as d}<div class:active={!!app.saved.activity[d.key]}><b>{app.saved.activity[d.key]||0}</b><small>{d.label}</small></div>{/each}</div></section>
<section class="insight-card"><h2>Boʻlimlar boʻyicha amaliyot</h2>{#each rows as row}<button class="progress-row" onclick={()=>openTopic(row.s.topics.find(t=>t.ex.some(e=>(e.kind==='func'||e.kind==='prog')&&!app.saved.solved[e.id]))?.id||row.s.topics[0].id,'mashq')}><span>{row.s.title}</span><progress max={row.total||1} value={row.done} aria-label={row.s.title}></progress><b>{row.done}/{row.total}</b><span aria-hidden="true">→</span></button>{/each}</section>
</div>

<style>
  .insight-page, .insight-card, .metric-grid article { min-width: 0; }
  .activity-grid { grid-template-columns: repeat(auto-fit, minmax(min(100%, 3.75rem), 1fr)); }
  .activity-grid b, .metric-grid strong { overflow-wrap: anywhere; }
  .progress-row > span, .progress-row > b { min-width: 0; overflow-wrap: anywhere; }
  @container (max-width: 40rem) {
    .progress-row { grid-template-columns: minmax(0, 1fr) auto; gap: .6rem; }
    .progress-row progress { grid-row: 2; grid-column: 1 / -1; }
    .progress-row > span:last-child { display: none; }
  }
</style>
