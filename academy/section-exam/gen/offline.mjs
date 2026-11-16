import fs from 'node:fs'
import crypto from 'node:crypto'
const paths=fs.readdirSync('dist',{recursive:true}).filter(p=>fs.statSync('dist/'+p).isFile()&&p!=='sw.js')
const version=crypto.createHash('sha256').update(paths.map(p=>fs.readFileSync('dist/'+p)).reduce((a,b)=>Buffer.concat([a,b]),Buffer.alloc(0))).digest('hex').slice(0,12)
fs.writeFileSync('dist/sw.js',`const cache='pa-'+self.registration.scope+'-${version}';self.addEventListener('install',e=>e.waitUntil(caches.open(cache).then(c=>c.addAll(${JSON.stringify(paths)}))));self.addEventListener('fetch',e=>{if(e.request.method==='GET'&&e.request.url.startsWith(self.registration.scope))e.respondWith(caches.open(cache).then(async c=>(await c.match(e.request))||(e.request.mode==='navigate'&&await c.match('index.html'))||fetch(e.request)))})`)
fs.copyFileSync('dist/index.html','dist/404.html')
