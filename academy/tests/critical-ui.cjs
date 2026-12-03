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
    const topic = course.sections.flatMap(s=>s.topics).find(t=>t.ex.some(e=>e.kind==='prog'));
    const index = topic.ex.findIndex(e=>e.kind==='prog');
    for (const [width,zoom,theme] of [[360,175,'dark'],[1280,100,'light'],[1920,50,'light']]) {
      const context = await browser.newContext({viewport:{width,height:900}}), p = await context.newPage();
      await p.addInitScript(state=>{if (!localStorage.getItem('mirae-academy:v1')) localStorage.setItem('mirae-academy:v1',JSON.stringify(state));}, {v:1,name:'Madina',theme,zoom,last:{topic:topic.id,tab:'mashq',ex:index}});
      await p.goto(url);
      for (const delay of [0,100,399]) {
        const code = `# reload ${width} ${delay}\nprint("oʻzgaruvchi, gʻoya, toʻplam, maʼlumot")\n`;
        await p.locator('.cm-content').first().fill(code);
        if (delay) await p.waitForTimeout(delay);
        await p.reload();
        await p.locator('.cm-content').first().waitFor();
        check(await p.evaluate(id=>JSON.parse(localStorage.getItem('mirae-academy:v1')).drafts[id],topic.ex[index].id) === code, `draft survives ${delay}ms reload at ${width}/${zoom}/${theme}`);
      }
      await p.locator('.cm-content').first().fill('# pagehide only');
      await p.evaluate(()=>window.dispatchEvent(new PageTransitionEvent('pagehide')));
      check(await p.evaluate(id=>JSON.parse(localStorage.getItem('mirae-academy:v1')).drafts[id],topic.ex[index].id)==='# pagehide only','pagehide flush without beforeunload');
      await context.close();
    }
    console.log(`PASS draft flush: ${assertions} assertions`);
    // Additional regressions are appended here, one per audited fix.
    console.log(`${assertions} critical UI assertions passed`);
  } finally { await browser.close();server.close(); }
})().catch(error=>{console.error(error);server.close();process.exitCode=1;});
