/* Run after npm run build. Requires Playwright + its Chromium browser.
   CHROMIUM_PATH and CHROMIUM_ARGS_JSON optionally select a managed browser. */
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');const path=require('node:path');const http=require('node:http');
const root=path.resolve(__dirname,'..');
const course=require('../src/data/course.json');
const practical=require('../src/data/practical.json');
for(const t of course.sections.flatMap(s=>s.topics)){const added=t.ex.filter(e=>e.collection==='quiz-formats-v1');t.ex=[...t.ex.filter(e=>e.collection!=='quiz-formats-v1'),...practical.filter(e=>e.topic===t.id),...added];}
const all=course.sections.flatMap(s=>s.topics.flatMap(t=>t.ex.map((e,index)=>({e,index,topic:t.id}))));
const sample=mode=>all.find(x=>x.e.mode===mode);
const types=['single','true_false','input','output','multiple','order'];
const errors=[];let assertions=0;
const check=(ok,msg)=>{assert(ok,msg);assertions++};
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.wasm':'application/wasm','.json':'application/json','.svg':'image/svg+xml','.png':'image/png'};
const server=http.createServer((req,res)=>{const file=path.join(root,'dist',decodeURIComponent(req.url.split('?')[0])==='/'?'index.html':decodeURIComponent(req.url.split('?')[0]));if(!file.startsWith(path.join(root,'dist')+path.sep)){res.writeHead(403).end();return}fs.readFile(file,(err,data)=>{if(err){res.writeHead(404).end();return}res.writeHead(200,{'Content-Type':mime[path.extname(file)]||'application/octet-stream'});res.end(data)})});
(async()=>{await new Promise(r=>server.listen(4193,'127.0.0.1',r));let browser;
try {
 browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH,args:JSON.parse(process.env.CHROMIUM_ARGS_JSON||'[]')}:{} )});
 for(const mode of types){
  const item=sample(mode),e=item.e;
  const context=await browser.newContext({viewport:{width:1440,height:960}});
  const p=await context.newPage();p.on('pageerror',err=>errors.push(err.message));p.on('console',m=>{if(['error','warning'].includes(m.type()))errors.push(m.text())});
  await p.addInitScript(({item})=>{if(!localStorage.getItem('mirae-academy:v1'))localStorage.setItem('mirae-academy:v1',JSON.stringify({v:1,name:'Madina',theme:'light',zoom:100,last:{topic:item.topic,tab:'mashq',ex:item.index}}));},{item});
  await p.goto('http://127.0.0.1:4193');await p.locator(`.quiz[data-mode="${mode}"]`).waitFor();
  check(await p.locator('.exercise-map').getAttribute('open')===null,'navigator starts compact');
  const initial=await p.locator('.ex-n').innerText();
  if(mode==='input'||mode==='output'){
   await p.locator('.written').fill('Notoʻgʻri javob');
   await p.locator('.check').click();await p.locator('.verdict.no').waitFor();
   await p.locator('.written').fill(e.accepted[0]);
  }else if(mode==='order'){
   await p.locator('.check').click();await p.locator('.verdict.no').waitFor();
   const order=e.items.map((_,i)=>i),target=e.validOrders[0];
   for(let i=0;i<target.length;i++){
    let at=order.indexOf(target[i]);
    while(at>i){await p.getByRole('button',{name:`${at+1}-qatorni yuqoriga`,exact:true}).click();[order[at-1],order[at]]=[order[at],order[at-1]];at--;}
   }
   check(initial===await p.locator('.ex-n').innerText(),'ordering controls do not navigate');
  }else if(mode==='multiple'){
   await p.locator('.opt').nth(e.answers[0]).click();await p.locator('.check').click();await p.locator('.verdict.no').waitFor();
   for(let i=0;i<e.options.length;i++)if(i!==e.answers[0])await p.locator('.opt').nth(i).click();
   await p.locator('.check').click();await p.locator('.verdict.no').waitFor();
   for(let i=0;i<e.options.length;i++)if(!e.answers.includes(i))await p.locator('.opt').nth(i).click();
  }else{
   const correct=mode==='true_false'?(e.truth?0:1):e.answer;
   await p.locator('.opt').nth(correct===0?1:0).click();
   check(await p.locator('.verdict.no').count()===0,'select does not auto-grade');
   await p.locator('.check').click();await p.locator('.verdict.no').waitFor();
   await p.locator('.opt').nth(correct).click();
  }
  const draft=await p.locator('div.quiz').evaluate(el=>({selected:[...el.querySelectorAll('.opt[aria-pressed=true]')].map(b=>b.textContent),text:el.querySelector('.written')?.value,order:[...el.querySelectorAll('.order-list pre')].map(b=>b.textContent)}));
  await p.reload();await p.locator(`.quiz[data-mode="${mode}"]`).waitFor();
  const restored=await p.locator('div.quiz').evaluate(el=>({selected:[...el.querySelectorAll('.opt[aria-pressed=true]')].map(b=>b.textContent),text:el.querySelector('.written')?.value,order:[...el.querySelectorAll('.order-list pre')].map(b=>b.textContent)}));
  assert.deepEqual(restored,draft);assertions++;
  await p.locator('.check').click();await p.locator('.verdict.ok').waitFor();
  await p.waitForFunction(id=>!!JSON.parse(localStorage.getItem('mirae-academy:v1')).solved[id], e.id);
  const xp=await p.evaluate(()=>JSON.parse(localStorage.getItem('mirae-academy:v1')).xp);
  check(xp>0,'correct answer awards XP: '+mode+' '+await p.evaluate(()=>localStorage.getItem('mirae-academy:v1')));
  // Capture all layouts in both themes with the completed state as well.
  for(const theme of ['light','dark'])for(const width of [360,390,768,1024,1280,1440,1920]){
   await p.setViewportSize({width,height:900});
   await p.evaluate(theme=>document.documentElement.dataset.theme=theme,theme);
   if(width<=768&&await p.locator('.side').count())await p.locator('.side .collapse').click();
   check(await p.locator('div.quiz').evaluate(el=>el.scrollWidth<=el.clientWidth+1),`${mode} quiz overflow ${width} ${theme}`);
   check(await p.locator('.ex-card').evaluate(el=>el.scrollWidth<=el.clientWidth+1),`${mode} card overflow ${width} ${theme}`);
   check(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`${mode} document overflow ${width}`);
  }
  await p.setViewportSize({width:1440,height:960});
  if(await p.locator('.reopen').count())await p.locator('.reopen').click();
  await p.evaluate(()=>{document.documentElement.dataset.theme='light';document.querySelector('main').scrollTop=0;});
  await p.waitForTimeout(250);
  const out=process.env.SCREENSHOT_DIR;if(out){fs.mkdirSync(out,{recursive:true});await p.screenshot({path:path.join(out,`quiz55-${mode}.png`)});}
  await p.getByRole('button',{name:'Qayta mashq',exact:true}).click();
  if(mode==='single'||mode==='true_false'){
   await p.locator('.opt').nth(mode==='single'?e.answer:e.truth?0:1).click();await p.locator('.check').click();await p.locator('.verdict.ok').waitFor();
   await p.waitForTimeout(300);check(await p.evaluate(()=>JSON.parse(localStorage.getItem('mirae-academy:v1')).xp)===xp,'replay cannot farm XP');
  }
  console.log('PASS',mode,'grading, reload, layout, retry');
  await context.close();
 }
 // Narrow fresh load, high zoom, bad draft and keyboard submit.
 const item=sample('output');const ctx=await browser.newContext({viewport:{width:390,height:844},reducedMotion:'reduce'});const p=await ctx.newPage();p.on('pageerror',e=>errors.push(e.message));
 await p.addInitScript(item=>{localStorage.setItem('mirae-academy:v1',JSON.stringify({v:1,name:'Madina',theme:'dark',zoom:175,last:{topic:item.topic,tab:'mashq',ex:item.index},drafts:{['quiz:'+item.e.id]:'broken json'}}));},item);
 await p.goto('http://127.0.0.1:4193');await p.locator('.written').waitFor();check(await p.locator('.written').inputValue()==='','bad draft recovers');
 check(await p.locator('.side').count()===0,'phone starts with full-width content');
 check(await p.locator('div.quiz').evaluate(e=>e.scrollWidth<=e.clientWidth+1),'175% zoom no quiz overflow');
 await p.locator('.written').fill(item.e.accepted[0]);await p.locator('.written').press('Control+Enter');await p.locator('.verdict.ok').waitFor();
 check(errors.length===0,'no browser errors: '+errors.join('\n'));
 await ctx.close();console.log(`${assertions} browser assertions passed`);
} finally {await browser?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;server.close()});
