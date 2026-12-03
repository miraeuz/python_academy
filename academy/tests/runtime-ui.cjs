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
    const context = await browser.newContext({viewport:{width:390,height:844}}), p = await context.newPage();
    await p.addInitScript(()=>localStorage.setItem('mirae-academy:v1',JSON.stringify({v:1,name:'Madina',theme:'dark',zoom:175})));
    await p.route('**/py-worker.js',()=>{});
    await p.clock.install();
    await p.goto(url);await menu(p,'Kod maydoni');
    await p.locator('.cm-content').fill('print(1)');
    await p.locator('.ed-head button').click();
    await p.clock.runFor(30001);
    await p.getByRole('button',{name:'Pythonni qayta yuklash',exact:true}).waitFor();
    check(await p.locator('.ed-head button').isEnabled(),'startup timeout releases Run');
    check((await p.locator('.out').first().innerText()).includes('30 soniyada'),'clear Uzbek startup deadline');
    check((await p.locator('.cm-content').innerText()).includes('print(1)'),'failed startup preserves editor');
    await p.unrouteAll({behavior:'ignoreErrors'});
    await p.getByRole('button',{name:'Pythonni qayta yuklash',exact:true}).click();
    await p.getByText('Python tayyor. Kodingizni qayta ishga tushiring.',{exact:true}).waitFor({timeout:45000});
    await p.locator('.ed-head button').click();
    await p.waitForFunction(()=>document.querySelector('.out pre')?.textContent==='1\n',{},{timeout:15000});
    check(await p.locator('.out pre').innerText()==='1\n','real Python runs after retry');
    await context.close();
    console.log(`${assertions} runtime UI assertions passed`);
  } finally { await browser.close();server.close(); }
})().catch(error=>{console.error(error);server.close();process.exitCode=1;});
