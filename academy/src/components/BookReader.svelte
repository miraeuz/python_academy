<script lang="ts">
import { onMount } from 'svelte';
import { getDocument, GlobalWorkerOptions, type PDFDocumentProxy, type RenderTask } from 'pdfjs-dist';
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url';
import type { Book } from '../lib/books';
GlobalWorkerOptions.workerSrc=workerUrl;
let {book,onClose}:{book:Book;onClose:()=>void}=$props();
let canvas:HTMLCanvasElement;let area:HTMLDivElement;
let page=$state(1),pageInput=$state(1),zoom=$state(100),busy=$state(true),error=$state(''),plain=$state(''),textMode=$state(false);
let document:PDFDocumentProxy|null=null,render:RenderTask|null=null,disposed=false,serial=0;
const key=$derived(`mirae-book:${book.id}`);
onMount(()=>{
 try{const saved=JSON.parse(localStorage.getItem(key)||'{}');page=Number.isInteger(saved.page)?Math.max(1,Math.min(book.pages,saved.page)):1;zoom=[75,100,125,150,175].includes(saved.zoom)?saved.zoom:100;}catch{}
 pageInput=page;
 const task=getDocument({url:book.file,isEvalSupported:false});
 task.promise.then(doc=>{if(disposed){void doc.destroy();return;}document=doc;void draw();}).catch(()=>{if(!disposed){error='Kitob ochilmadi. Qayta ochib koʻring.';busy=false;}});
 const observer=new ResizeObserver(()=>{if(document)void draw();});observer.observe(area);
 return()=>{disposed=true;serial++;observer.disconnect();render?.cancel();void task.destroy();};
});
async function draw(){
 if(!document||disposed)return;
 const token=++serial;busy=true;error='';
 const previous=render;render=null;previous?.cancel();
 try{
  if(previous)await previous.promise.catch(()=>{});
  const p=await document.getPage(page);if(token!==serial||disposed)return;
  const base=p.getViewport({scale:1});
  const width=Math.max(200,area.clientWidth-40);const scale=Math.min(width/base.width,2)*zoom/100;
  const viewport=p.getViewport({scale});const ratio=Math.min(devicePixelRatio||1,2);
  canvas.width=Math.floor(viewport.width*ratio);canvas.height=Math.floor(viewport.height*ratio);canvas.style.width=`${viewport.width}px`;canvas.style.height=`${viewport.height}px`;
  render=p.render({canvas,viewport,transform:ratio===1?undefined:[ratio,0,0,ratio,0,0]});await render.promise;
  const text=await p.getTextContent();if(token!==serial||disposed)return;
  plain=text.items.map(item=>'str' in item?item.str+('hasEOL' in item&&item.hasEOL?'\n':' '):'').join('');
  try{localStorage.setItem(key,JSON.stringify({page,zoom}));}catch{}
 }catch(e){if(token===serial&&!disposed&&(e as Error).name!=='RenderingCancelledException')error='Sahifani koʻrsatishda xato. Boshqa sahifani tanlang.';}
 finally{if(token===serial&&!disposed)busy=false;}
}
function navigate(n:number){if(!Number.isFinite(n))return;page=Math.max(1,Math.min(book.pages,Math.floor(n)));pageInput=page;area?.scrollTo(0,0);void draw();}
</script>
<div class="reader">
<header class="reader-top"><button class="btn-ghost sm" onclick={onClose}>← Kutubxona</button><div><h1>{book.title}</h1><p>{book.authors}</p></div><span class="reader-offline">Oflayn PDF</span></header>
<div class="reader-controls"><button class="btn-ghost sm" disabled={page<=1} onclick={()=>navigate(page-1)} aria-label="Oldingi sahifa">←</button><form onsubmit={e=>{e.preventDefault();navigate(pageInput);}}><label>Sahifa <input aria-label="Sahifa raqami" type="number" min="1" max={book.pages} bind:value={pageInput}/></label><span>/ {book.pages}</span><button class="btn-ghost sm" type="submit">Oʻtish</button></form><button class="btn-ghost sm" disabled={page>=book.pages} onclick={()=>navigate(page+1)} aria-label="Keyingi sahifa">→</button><label>Masshtab <select bind:value={zoom} onchange={()=>void draw()}>{#each [75,100,125,150,175] as n}<option value={n}>{n}%</option>{/each}</select></label><button class="btn-ghost sm" aria-pressed={textMode} onclick={()=>textMode=!textMode}>{textMode?'PDF koʻrinishi':'Matn koʻrinishi'}</button></div>
<div class="reader-layout"><aside><h2>Kitob boʻlimlari</h2>{#each book.contents as [label,n]}<button class:active={page===n} onclick={()=>navigate(n as number)}><span>{label}</span><small>{n}</small></button>{/each}<p>PDF sahifa raqamlari. Oʻqilgan joy shu qurilmada eslab qolinadi.</p><p>Kitoblar asl nusxada: ayrim eski yoki xato izohlar tuzatilgan ilova darslari bilan solishtirilsin.</p></aside><div class="pdf-area" bind:this={area} aria-busy={busy}>{#if busy}<p class="reader-status" role="status">Sahifa yuklanmoqda…</p>{/if}{#if error}<p role="alert">{error}</p>{/if}<canvas bind:this={canvas} class:hidden={textMode} aria-label={`${book.title}, ${page}-sahifa`}></canvas>{#if textMode}<pre class="pdf-text">{plain||'Bu sahifada ajratib olinadigan matn yoʻq. PDF koʻrinishidan foydalaning.'}</pre>{/if}</div></div>
</div>
<style>
.reader{padding:1.25rem;display:grid;grid-template-rows:auto auto minmax(0,1fr);height:100%;gap:1rem;min-width:0}.reader-top{display:flex;align-items:center;gap:1rem}.reader-top h1{font-size:1.15rem;margin:0}.reader-top p{font-size:.8rem;color:var(--text-2);margin:.4rem 0}.reader-offline{margin-left:auto;font-size:.75rem;color:var(--turq)}.reader-controls{display:flex;align-items:center;flex-wrap:wrap;gap:.7rem;padding:.8rem;background:var(--surface);border:1px solid var(--line);border-radius:1rem}.reader-controls form{display:flex;align-items:center;gap:.5rem}.reader-controls label{font-size:.8rem}.reader-controls input{width:4.5rem}.reader-controls input,.reader-controls select{background:var(--bg);border:1px solid var(--line);padding:.5rem;border-radius:.5rem;color:var(--text)}.reader-layout{display:grid;grid-template-columns:15rem minmax(0,1fr);gap:1rem;min-height:0}.reader-layout aside{overflow:auto;background:var(--surface);padding:1rem;border-radius:1rem;border:1px solid var(--line)}aside h2{font-size:.95rem}aside button{display:flex;justify-content:space-between;gap:.7rem;width:100%;text-align:left;padding:.65rem;border:0;border-radius:.5rem;background:none;color:var(--text-2)}aside button:hover,aside button.active{background:var(--surface-2);color:var(--lapis)}aside p{font-size:.75rem;line-height:1.6;color:var(--text-3)}.pdf-area{overflow:auto;padding:20px;background:#bfc0ca;border-radius:1rem;position:relative}.pdf-area canvas{display:block;margin:auto;background:white;box-shadow:0 4px 24px #0003}.hidden{display:none!important}.reader-status{position:sticky;top:0;background:var(--surface);color:var(--text);padding:.7rem;border-radius:.5rem;z-index:1}.pdf-text{white-space:pre-wrap;overflow-wrap:anywhere;font:1rem/1.8 var(--body);background:var(--surface);color:var(--text);padding:1.5rem;border-radius:.7rem;margin:0}@media(max-width:1000px){.reader-layout{grid-template-columns:minmax(0,1fr)}.reader-layout aside{display:none}.reader-offline{display:none}}

.reader{min-height:100%;height:auto;grid-template-rows:auto auto minmax(16rem,1fr)}
.reader-top{flex-wrap:wrap}.reader-top>div{flex:1 1 12rem;min-width:0;overflow-wrap:anywhere}
.reader-controls>*{min-width:0;max-width:100%}.reader-controls form{flex-wrap:wrap}
.reader-controls label{display:flex;align-items:center;flex-wrap:wrap;gap:.4rem;min-width:0}
.reader-controls input,.reader-controls select{max-width:100%}
.reader-layout{min-height:16rem;height:65vh}.pdf-area{min-width:0}
@container(max-width:40rem){.pdf-text{padding:.75rem}.pdf-area{padding:.5rem}.reader-layout{grid-template-columns:minmax(0,1fr)}.reader-layout aside{display:none}}
</style>
