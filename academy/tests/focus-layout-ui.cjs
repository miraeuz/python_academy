/* npm run build first; requires Playwright/Chromium (same setup as quiz-ui.cjs). */
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), http = require('node:http');
const root = path.resolve(__dirname, '..');
const course = require('../src/data/course.json');
const mime = {'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.wasm':'application/wasm','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.pdf':'application/pdf','.woff':'font/woff','.woff2':'font/woff2'};
const server = http.createServer((req,res) => {
  const file = path.join(root,'dist',decodeURIComponent(req.url.split('?')[0]) === '/' ? 'index.html' : decodeURIComponent(req.url.split('?')[0]));
  if (!file.startsWith(path.join(root,'dist') + path.sep)) { res.writeHead(403).end(); return; }
  fs.readFile(file,(err,data) => { res.writeHead(err ? 404 : 200, {'Content-Type':mime[path.extname(file)] || 'application/octet-stream'});res.end(data); });
});
let assertions = 0;
const check = (condition, label) => { assert(condition,label);assertions++; };
const url = 'http://127.0.0.1:4201';
async function menu(p,name) {
  if (await p.locator('.reopen').count()) await p.locator('.reopen').click();
  await p.getByRole('button',{name:'Menyu',exact:true}).click();
  await p.locator('.main-nav').getByRole('button',{name,exact:true}).click();
}
(async () => {
  await new Promise(resolve => server.listen(4201,'127.0.0.1',resolve));
  const browser = await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH,args:JSON.parse(process.env.CHROMIUM_ARGS_JSON || '[]')} : {})});
  try {
    const errors=[];
    for (const theme of ['light','dark']) for (const width of [360,768,1280,1920]) for (const zoom of [50,100,175]) {
      const label=`${width}px/${zoom}%/${theme}`;
      const context=await browser.newContext({viewport:{width,height:900},reducedMotion:'reduce'}),p=await context.newPage();
      p.on('pageerror',e=>errors.push(e.message));
      // Layout tests do not need a runtime; actual startup is covered by runtime-ui.cjs.
      await p.route('**/py-worker.js',r=>r.fulfill({contentType:'text/javascript',body:'postMessage({type:"ready",version:"layout-fixture"})'}));
      await p.addInitScript(state=>localStorage.setItem('mirae-academy:v1',JSON.stringify(state)),{v:1,name:'Madina',theme,zoom});
      await p.goto(url);await p.locator('.shell').waitFor();await p.evaluate(()=>document.fonts.ready);
      if(await p.locator('.reopen').count())await p.locator('.reopen').click();
      await p.locator('.academy-sidebar .search').click();
      await p.locator('dialog[open] input').waitFor();
      check(await p.locator('dialog input').evaluate(e=>e===document.activeElement),'initial focus '+label);
      check(await p.locator('.pal').evaluate(e=>e.scrollWidth<=e.clientWidth+1&&e.getBoundingClientRect().bottom<=innerHeight),'dialog fits '+label);
      check(await p.locator('.pal').evaluate(e=>getComputedStyle(e).animationName==='none'),'reduced motion '+label);
      for (const key of ['Shift+Tab',...Array(18).fill('Tab')]) {
        await p.keyboard.press(key);
        check(await p.evaluate(()=>!!document.activeElement?.closest('dialog')),'focus contained '+key+' '+label);
      }
      await p.keyboard.press('Escape');
      check(await p.locator('dialog').count()===0,'Escape from result closes '+label);
      check(await p.locator('.academy-sidebar .search').evaluate(e=>e===document.activeElement),'focus restored '+label);
      await p.keyboard.press('Control+k');await p.locator('dialog input').fill('zzzz-no-such-topic');
      await p.keyboard.press('Shift+Tab');check(await p.getByRole('button',{name:'Qidiruvni yopish'}).evaluate(e=>e===document.activeElement),'empty results wrap '+label);
      await p.keyboard.press('Escape');
      await menu(p,'Natijalarim');
      for (const page of ['Progress','Library','BookReader']) {
        if(page==='Library')await menu(p,'Kutubxona');
        if(page==='BookReader') {await p.locator('.book-card').first().click();await p.locator('.pdf-area[aria-busy=false]').waitFor({timeout:30000});}
        const sizes=await p.locator('main').evaluate(main=>({scroll:main.scrollWidth,client:main.clientWidth,off:[...main.querySelectorAll('button,input,select,textarea,h1,h2,p,small')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.right>innerWidth+2||r.left< -2)}).map(e=>e.textContent?.slice(0,60))}));
        check(sizes.scroll<=sizes.client+1,`${page} main overflow ${label}: ${JSON.stringify(sizes)}`);
        check(!sizes.off.length,`${page} clipped controls ${label}: ${JSON.stringify(sizes)}`);
        if(page==='Progress')check(await p.locator('.activity-grid>div').evaluateAll(es=>es.every(e=>e.scrollWidth<=e.clientWidth+1)),'activity date cells fit '+label);
        if(page==='BookReader') {
          const next=p.getByRole('button',{name:'Keyingi sahifa',exact:true});await next.click();
          check(await p.getByRole('spinbutton',{name:'Sahifa raqami'}).inputValue()==='2','PDF navigation remains available '+label);
          await p.getByRole('button',{name:'Matn koʻrinishi',exact:true}).click();
          check(await p.locator('.pdf-text').isVisible(),'PDF text alternative available '+label);
        }
        if(process.env.SCREENSHOT_DIR && ((width===360 && zoom===175)||(width===1280 && zoom===100))) {fs.mkdirSync(process.env.SCREENSHOT_DIR,{recursive:true});await p.locator('main').evaluate(e=>e.scrollTop=0);await p.screenshot({path:path.join(process.env.SCREENSHOT_DIR,`${page}-${width}-${zoom}-${theme}.png`)});}
      }
      await context.close();console.log('PASS focus/reflow',label);
    }
    check(!errors.length,'no browser errors: '+errors.join('; '));
    console.log(`${assertions} focus/layout UI assertions passed`);
  } finally { await browser.close();server.close(); }
})().catch(error=>{console.error(error);server.close();process.exitCode=1;});
