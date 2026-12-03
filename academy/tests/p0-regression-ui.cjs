const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http'),assert=require('node:assert/strict');
// Uses standard Playwright Chromium, or the same optional managed browser as quiz-ui.cjs.
const root=path.resolve(process.env.APP_ROOT||path.join(__dirname,'..')),stage=Number(process.env.STAGE||10),out=path.resolve(process.env.SCREENSHOT_DIR||path.join(__dirname,'../../CRITICAL-FIXES/verification/local-p0'));
fs.mkdirSync(out,{recursive:true});
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.wasm':'application/wasm','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.ttf':'font/ttf','.woff2':'font/woff2','.woff':'font/woff'};
const server=http.createServer((q,r)=>fs.readFile(path.join(root,'dist',q.url==='/'?'index.html':decodeURIComponent(q.url.split('?')[0])),(e,b)=>{r.writeHead(e?404:200,{'Content-Type':mime[path.extname(q.url)]||'text/html'});r.end(b)}));
const course=require(path.join(root,'src/data/course.json')),practical=require(path.join(root,'src/data/practical.json'));
for(const t of course.sections.flatMap(s=>s.topics)){const added=t.ex.filter(e=>e.collection==='quiz-formats-v1');t.ex=[...t.ex.filter(e=>e.collection!=='quiz-formats-v1'),...practical.filter(e=>e.topic===t.id),...added];}
const all=course.sections.flatMap(s=>s.topics.flatMap(t=>t.ex.map((e,index)=>({e,index,topic:t.id}))));
const written=all.find(x=>x.e.mode==='output'),coded=all.find(x=>x.e.kind==='prog'&&x.e.tests.length>=3);
let checks=0;const observations=[],errors=[];function check(ok,msg){assert(ok,msg);checks++;}
async function menu(p,name){if(await p.locator('.reopen').count())await p.locator('.reopen').click();await p.getByRole('button',{name:'Menyu',exact:true}).click();await p.locator('.main-nav').getByRole('button',{name,exact:true}).click();}
async function overflow(p){return p.locator('main').evaluate(main=>[...main.querySelectorAll('button,input,textarea,select,h1,h2,p')].filter(e=>{let b=e.getBoundingClientRect();return b.width&&b.height&&(b.right>innerWidth+2||b.left< -2)}).map(e=>({cls:e.className,text:e.textContent?.slice(0,50),right:e.getBoundingClientRect().right})).slice(0,10));}
function luminance(rgb){const a=rgb.match(/[\d.]+/g).slice(0,3).map(Number).map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return a.reduce((sum,v,i)=>sum+v*[.2126,.7152,.0722][i],0)}
function contrast(fg,bg){let a=luminance(fg),b=luminance(bg);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)}
(async()=>{await new Promise(r=>server.listen(4196,'127.0.0.1',r));const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH,args:JSON.parse(process.env.CHROMIUM_ARGS_JSON||'[]')}:{})});
try{
for(const theme of ['light','dark'])for(const width of JSON.parse(process.env.WIDTHS||'[360,1280]'))for(const zoom of JSON.parse(process.env.ZOOMS||'[50,100,175]')){
 const ctx=await browser.newContext({viewport:{width,height:900},reducedMotion:process.env.MOTION||'reduce'}),p=await ctx.newPage();p.on('pageerror',e=>errors.push(e.message));
 await p.addInitScript(({theme,zoom,last})=>localStorage.setItem('mirae-academy:v1',JSON.stringify({v:1,name:'Madina Karimova',theme,zoom,last})),{theme,zoom,last:stage===8?{topic:written.topic,tab:'mashq',ex:written.index}:undefined});
 await p.goto('http://127.0.0.1:4196');await p.locator('h1').waitFor();await p.evaluate(()=>document.fonts.ready);
 if(stage===2){
  check((await overflow(p)).length===0,`Home overflow ${width}/${zoom}/${theme}: ${JSON.stringify(await overflow(p))}`);
  if(width===1280&&zoom===100){const geo=await p.locator('.cont').evaluate(e=>({height:e.getBoundingClientRect().height,cta:e.querySelector('.btn-primary').getBoundingClientRect().top}));observations.push({theme,geo});check(geo.height<400,'hero below 400 px at desktop 100%');await p.screenshot({path:path.join(out,`home-after-${theme}.png`)});}
 }
 if(stage===1||stage===4||stage===5){
  await menu(p,'Kod maydoni');await p.locator('.playground-output').waitFor();
  if(stage===1){const s=await p.locator('.playground-output').evaluate(e=>{const s=getComputedStyle(e);return {filter:s.backdropFilter,padding:s.padding,width:s.width}});check(s.filter==='none','workspace has no navigation blur');check(s.padding==='0px','workspace has no navigation padding');}
  if(stage===5)check((await overflow(p)).length===0,`Playground overflow ${width}/${zoom}/${theme}: ${JSON.stringify(await overflow(p))}`);
  if(stage===4){const pair=await p.locator('.ph').evaluate(e=>({fg:getComputedStyle(e).color,bg:getComputedStyle(e.closest('.box')).backgroundColor}));check(contrast(pair.fg,pair.bg)>=4.5,`Playground hint contrast ${theme}`);const gutter=await p.locator('.cm-gutters').first().evaluate(e=>({fg:getComputedStyle(e).color,bg:getComputedStyle(e.closest('.cm-editor')).backgroundColor}));check(contrast(gutter.fg,gutter.bg)>=4.5,`gutter contrast ${theme}`);observations.push({theme,width,zoom,hintContrast:contrast(pair.fg,pair.bg),gutterContrast:contrast(gutter.fg,gutter.bg)});}
  if(stage===5)for(const label of ['Amaliy mashgʻulot','Takrorlash','Sozlamalar']){await menu(p,label);check((await overflow(p)).length===0,`${label} overflow ${width}/${zoom}/${theme}: ${JSON.stringify(await overflow(p))}`);}
 }
 if(stage===3){
  if(await p.locator('.reopen').count())await p.locator('.reopen').click();await p.getByRole('button',{name:'Mavzular',exact:true}).click();await p.locator('.tree .topic').first().click();await p.locator('.lesson').waitFor();
  const targets=await p.locator('.lc .ic,.lc .run,.academy-sidebar .collapse,.reopen').evaluateAll(es=>es.map(e=>({label:e.getAttribute('title')||e.getAttribute('aria-label'),w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height})));targets.forEach(t=>check(t.w>=24&&t.h>=24,`target ${t.label} ${t.w}x${t.h} ${zoom}`));observations.push({theme,width,zoom,targets:targets.slice(0,3)});
 }
 if(stage===6){
  await menu(p,'Amaliy mashgʻulot');check(await p.locator('.overline').innerText()==='MIRAE ACADEMY · PYTHON AMALIYOTI','Uzbek practice label');
  await p.evaluate(()=>localStorage.removeItem('mirae-academy:v1'));
  // A new context below tests the first-open copy; the initial-state script intentionally seeds named users here.
 }
 if(stage===10){
  check((await overflow(p)).length===0,`final Home overflow ${width}/${zoom}/${theme}`);
  await menu(p,'Kod maydoni');
  const styles=await p.locator('.playground-output').evaluate(e=>({blur:getComputedStyle(e).backdropFilter,padding:getComputedStyle(e).padding}));check(styles.blur==='none'&&styles.padding==='0px','sidebar isolation retained');
  check((await overflow(p)).length===0,`final Playground overflow ${width}/${zoom}/${theme}`);
  const toolbar=await p.locator('.ed-head').evaluate(e=>{const b=e.getBoundingClientRect();return [...e.querySelectorAll('button,.file')].every(x=>{const r=x.getBoundingClientRect();return r.right<=b.right+1&&r.left>=b.left-1&&r.bottom<=b.bottom+1})});check(toolbar,'workspace toolbar children fit inside panel');
  if(width===1280&&zoom===100){
    await p.locator('.cm-content').fill('# oʻzgaruvchi');await p.locator('.ed-head button').click();await p.locator('.out .empty').waitFor({timeout:60000});
    for(const selector of ['.out .empty','.out .lbl','.out .ms']){const pair=await p.locator(selector).first().evaluate(e=>({fg:getComputedStyle(e).color,bg:getComputedStyle(e.closest('.out')).backgroundColor}));check(contrast(pair.fg,pair.bg)>=4.5,'actual empty-output text contrast '+selector);observations.push({theme,selector,contrast:contrast(pair.fg,pair.bg)});}
    check(await p.locator('.cm-content').innerText()==='# oʻzgaruvchi','actual Python execution preserves draft');
  }
  for(const label of ['Amaliy mashgʻulot','Takrorlash','Sozlamalar']){await menu(p,label);check((await overflow(p)).length===0,`final ${label} overflow ${width}/${zoom}/${theme}`);}
  const longName='Oʻzgaruvchi Gʻoya Toʻplam Maʼlumot Oʻzgaruvchi Gʻoya';await p.locator('#nm').fill(longName);await p.getByRole('button',{name:'Saqlash',exact:true}).click();
  check((await overflow(p)).length===0,'long profile name fits');
  for(let i=0;i<2;i++){await p.locator('.btn-danger').click();check((await overflow(p)).length===0,'reset confirmation fits');check(await p.locator('.btn-danger').evaluate(e=>e.scrollWidth<=e.clientWidth+1&&e.scrollHeight<=e.clientHeight+1),'reset text not internally clipped');}
  await p.getByRole('button',{name:'Bekor qilish',exact:true}).click();check(await p.locator('.btn-danger').innerText()==='Natijalarni tozalash','reset cancellation retained');
  if(width===360&&zoom===175){await p.screenshot({path:path.join(out,`settings-final-${theme}.png`)});}
 }
 if(stage===9){
  await menu(p,'Kod maydoni');const words=['oʻzgaruvchi','gʻoya','toʻplam','maʼlumot'];
  const code='# '+words.join('  ');await p.locator('.cm-content').fill(code);await p.evaluate(()=>document.fonts.ready);
  check(await p.locator('.cm-content').innerText()===code,'editor preserves Uzbek codepoints and double spaces');
  for(const weight of [400,700]){
    const widths=await p.evaluate(async ({words,weight})=>{
      const holder=document.createElement('div');holder.id='font-probes';holder.style.cssText='position:fixed;top:0;left:0;pointer-events:none;z-index:99999;background:var(--surface);color:var(--text)';
      for(const [i,word] of words.entries()){const e=document.createElement('span');e.id='font-probe-'+i;e.textContent=word;e.style.cssText=`display:block;font-family:var(--mono);font-size:1.25rem;font-weight:${weight};white-space:pre;font-variant-ligatures:none`;holder.append(e)}
      const ui=document.createElement('span');ui.id='ui-font-probe';ui.style.fontFamily='var(--body)';ui.textContent=words.join(' ');holder.append(ui);document.body.append(holder);await document.fonts.ready;
      return words.map((word,i)=>{const el=document.getElementById('font-probe-'+i),r=document.createRange();return {word,widths:[...word].map((_,j)=>{r.setStart(el.firstChild,j);r.setEnd(el.firstChild,j+1);return r.getBoundingClientRect().width})}});
    },{words,weight});
    for(const row of widths){check(Math.max(...row.widths)-Math.min(...row.widths)<.15,`uniform code-cell advance ${row.word} weight ${weight} ${zoom}: ${row.widths}`)}
    const cdp=await ctx.newCDPSession(p);await cdp.send('DOM.enable');await cdp.send('CSS.enable');const {root:dom}=await cdp.send('DOM.getDocument');
    const fonts=[];for(const selector of ['#font-probe-0','#font-probe-1','#font-probe-2','#font-probe-3','#ui-font-probe']){const {nodeId}=await cdp.send('DOM.querySelector',{nodeId:dom.nodeId,selector});fonts.push({selector,...await cdp.send('CSS.getPlatformFontsForNode',{nodeId})});}
    for(const f of fonts.slice(0,3))check(f.fonts.some(x=>x.familyName==='Mirae Uzbek Mono'&&x.isCustomFont),'U+02BB rendered by bundled fallback');
    check(fonts[3].fonts.every(x=>x.familyName==='JetBrains Mono'),'U+02BC stays in JetBrains Mono');
    check(fonts[4].fonts.every(x=>x.familyName==='Onest'),'UI words stay in Onest');
    observations.push({theme,width,zoom,weight,widths,fonts});await cdp.detach();await p.locator('#font-probes').evaluate(e=>e.remove());
  }
 }
 if(stage===8){
  await p.locator('.written').waitFor();await p.keyboard.press('Tab');await p.locator('.written').focus();
  const focus=await p.locator('.written').evaluate(e=>({focus:e.matches(':focus-visible'),outline:getComputedStyle(e).outlineColor,width:getComputedStyle(e).outlineWidth,bg:getComputedStyle(e).backgroundColor}));
  check(focus.focus&&parseFloat(focus.width)>=3,'written focus visible');check(contrast(focus.outline,focus.bg)>=3,'written focus contrast');
  const cc=await browser.newContext({viewport:{width,height:900}}),cp=await cc.newPage();
  await cp.addInitScript(({theme,zoom,coded})=>localStorage.setItem('mirae-academy:v1',JSON.stringify({v:1,name:'Madina',theme,zoom,last:{topic:coded.topic,tab:'mashq',ex:coded.index}})),{theme,zoom,coded});
  await cp.goto('http://127.0.0.1:4196');const summary=cp.locator('.sample summary').first();await summary.waitFor();await cp.keyboard.press('Tab');await summary.focus();
  const outline=await summary.evaluate(e=>({focus:e.matches(':focus-visible'),width:getComputedStyle(e).outlineWidth,color:getComputedStyle(e).outlineColor,brand:getComputedStyle(document.documentElement).getPropertyValue('--lapis').trim()}));
  check(outline.focus&&parseFloat(outline.width)>=2,'sample summary visible focus');check(outline.color!=='rgba(0, 0, 0, 0)','sample summary outline opaque');await cc.close();observations.push({theme,width,zoom,focus,outline});
 }
 if(stage===7){await menu(p,'Kutubxona');const card=p.locator('.book-card').first();await card.scrollIntoViewIfNeeded();await p.evaluate(()=>Promise.all(document.getAnimations().map(a=>a.finished.catch(()=>{}))));const before=await card.boundingBox();await card.hover();await p.evaluate(()=>Promise.all(document.getAnimations().map(a=>a.finished.catch(()=>{}))));const after=await card.boundingBox();check(Math.abs(before.y-after.y)<.1,'book card does not jump on hover');check(await card.evaluate(e=>getComputedStyle(e).transform)==='none','no book card transform');}
 await ctx.close();
}
if(stage===6){
 const ctx=await browser.newContext(),p=await ctx.newPage();await p.goto('http://127.0.0.1:4196');
 check(await p.getByText('Qisqa darslar, jonli kod va amaliy mashqlar.',{exact:false}).count()===1,'activation copy no stale count');
 check(!await p.getByText('20 ta mashq',{exact:false}).count(),'stale 20 count removed');await ctx.close();
 const quiz=fs.readFileSync(path.join(root,'src/components/ExQuiz.svelte'),'utf8');check(!quiz.includes('Tekshirish <span>↵</span>'),'misleading Enter removed');check(quiz.includes('Ctrl / ⌘ + Enter'),'accurate shortcut retained');
}
check(errors.length===0,'browser errors '+errors.join('\n'));
}finally{await browser.close();server.close();fs.writeFileSync(path.join(out,`fix-${String(stage).padStart(2,'0')}-ui.json`),JSON.stringify({checks,observations,errors},null,2));console.log(`P0-${String(stage).padStart(2,'0')}: ${checks} assertions passed`)}
})().catch(e=>{console.error(e);process.exitCode=1;server.close()});
