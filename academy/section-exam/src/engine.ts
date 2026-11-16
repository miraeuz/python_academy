import exam from '../bank/exam.json'
import sample from '../bank/sample.json'
import {z} from 'zod'
import exam3 from '../section3/bank/exam.json'
import sample3 from '../section3/bank/sample.json'
export const banks = new URLSearchParams(location.search).get('section') === '3' ? {exam:exam3,sample:sample3} : {exam,sample}
export const N = banks.exam.meta.bo_lim
export type Mode=keyof typeof banks
const schema=z.object({id:z.string(),mode:z.enum(['exam','sample']),name:z.string(),group:z.string(),seed:z.number(),part:z.number().int().min(1).max(3),index:z.number().int().nonnegative(),phase:z.enum(['work','transition','review','result']),ids:z.array(z.array(z.string())).length(3),answers:z.record(z.string(),z.array(z.string())),flags:z.array(z.string()),scores:z.record(z.string(),z.number()),started:z.number(),deadline:z.number(),updated:z.number(),codeHash:z.string(),finished:z.number().optional()})
export type Attempt=z.infer<typeof schema>
export const key=(m:Mode)=>'pa-b'+N+':'+m+':v1'
export function read(m:Mode){try{const a=schema.parse(JSON.parse(localStorage.getItem(key(m))||'null'));const b=banks[m];if(a.mode!==m||a.ids.some((v,i)=>v.length!==(i===2?b.practical_problems.length:m==='exam'?50:20)||v.some(id=>!(i===2?b.practical_problems:b.questions).some(q=>q.id===id)))||a.index>=a.ids[a.part-1].length)return null;return a}catch{return null}}
function random(seed:number){return ()=>{let t=seed+=0x6D2B79F5;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return ((t^t>>>14)>>>0)/4294967296}}
export function shuffle<T>(a:T[],r:()=>number){const v=[...a];for(let i=v.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[v[i],v[j]]=[v[j],v[i]]}return v}
export function start(mode:Mode,name='',group='',codeHash=''):Attempt{const b=banks[mode],seed=crypto.getRandomValues(new Uint32Array(1))[0],r=random(seed),now=Date.now()
const ids=[1,2].map(part=>{const topics=b.topics_distribution.filter(t=>t.part===part),total=mode==='exam'?50:20,pool=b.questions.filter(q=>q.part===part).length;const slices=topics.map(t=>({topic:t.topic,raw:t.questions*total/pool,n:Math.floor(t.questions*total/pool)}));let left=total-slices.reduce((a,t)=>a+t.n,0);for(const t of [...slices].sort((a,b)=>(b.raw-b.n)-(a.raw-a.n)).slice(0,left))t.n++;return shuffle(slices.flatMap(t=>shuffle(b.questions.filter(q=>q.topic===t.topic),r).slice(0,t.n).map(q=>q.id)),r)})
ids.push(b.practical_problems.map(p=>p.id));return {id:crypto.randomUUID(),seed,ids,part:1,index:0,phase:'work',mode,name,group,answers:{},flags:[],scores:{},started:now,updated:now,deadline:now+3600000,codeHash}}
export function correct(q:typeof exam.questions[number],v:string[]){if(q.type==='output')return v[0]?.replace(/\r\n/g,'\n').trimEnd()===q.answer[0].trimEnd();if(q.type==='fill_blank')return q.answer.includes((v[0]||'').trim());return [...v].sort().join('|')===[...q.answer].sort().join('|')}
export function grade(a:Attempt){const b=banks[a.mode];return a.ids.map((ids,i)=>ids.reduce((s,id)=>s+(i===2?a.scores[id]||0:Number(correct(b.questions.find(q=>q.id===id)!,a.answers[id]||[]))),0))}

export function orderedOptions(q:typeof exam.questions[number],seed:number){let h=seed;for(const c of q.id)h=Math.imul(h^c.charCodeAt(0),16777619);return shuffle(q.options,random(h))}
