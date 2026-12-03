// Compile the real rune module, then drive its Worker boundary with deterministic timers.
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFile,writeFile,unlink} from 'node:fs/promises';
import ts from 'typescript';
import {compileModule} from 'svelte/compiler';
const source = await readFile(new URL('../src/lib/python.svelte.ts',import.meta.url),'utf8');
const js = ts.transpileModule(source,{compilerOptions:{target:ts.ScriptTarget.ESNext,module:ts.ModuleKind.ESNext}}).outputText;
const generated = new URL('./.runtime-under-test.mjs',import.meta.url);
await writeFile(generated,compileModule(js,{filename:'python.svelte.js',generate:'client'}).js.code);
let serial=0;
async function fixture(t) {
  const old={Worker:globalThis.Worker,document:globalThis.document};
  const workers=[];
  class FakeWorker {
    constructor(){workers.push(this);}
    terminate(){this.terminated=true;}
    emit(data){this.onmessage?.({data});}
    postMessage(data){this.last=data;}
  }
  globalThis.Worker=FakeWorker;globalThis.document={baseURI:'https://example.invalid/'};
  t.mock.timers.enable({apis:['setTimeout']});
  t.after(()=>{globalThis.Worker=old.Worker;globalThis.document=old.document;t.mock.timers.reset();});
  return {py:await import(generated.href+'?test='+serial++),workers};
}
try {
await test('startup times out at 30 seconds and resolves the waiting run',async t=>{
  const {py,workers}=await fixture(t);const running=py.runCode('print(1)');
  t.mock.timers.tick(29999);assert.equal(py.py.status,'loading');
  t.mock.timers.tick(1);const result=await running;
  assert.equal(result.error.type,'RuntimeStartup');assert.match(result.error.msg,/30 soniyada/);assert.equal(py.py.status,'error');assert.equal(workers[0].terminated,true);
});
await test('retry is idempotent, ignores a late old worker, and runs code',async t=>{
  const {py,workers}=await fixture(t);const initial=py.warmUp();const late=workers[0].onmessage;
  const rejected=assert.rejects(initial);t.mock.timers.tick(30000);await rejected;
  const one=py.retryPython(),two=py.retryPython();assert.equal(one,two);assert.equal(workers.length,2);
  late({data:{type:'ready',version:'stale'}});assert.equal(py.py.status,'loading');
  workers[1].emit({type:'ready',version:'current'});await one;
  t.mock.timers.tick(30000);assert.equal(py.py.status,'ready');
  const running=py.runCode('print(1)');await Promise.resolve();
  workers[1].emit({type:'result',id:workers[1].last.id,data:{stdout:'1\n',error:null}});
  assert.equal((await running).stdout,'1\n');
});
await test('fatal startup is recoverable without an automatic retry loop',async t=>{
  const {py,workers}=await fixture(t);const first=py.warmUp(),rejected=assert.rejects(first);
  workers[0].emit({type:'fatal',message:'load failed'});await rejected;
  await assert.rejects(py.warmUp());assert.equal(workers.length,1);
  const retry=py.retryPython();workers[1].emit({type:'ready',version:'ok'});await retry;
  assert.equal(py.py.status,'ready');
});
await test('ready worker crash ends a waiting run and permits retry',async t=>{
  const {py,workers}=await fixture(t);const first=py.warmUp();workers[0].emit({type:'ready',version:'ok'});await first;
  const running=py.runCode('print(1)');await Promise.resolve();workers[0].onerror({message:'crash'});
  assert.equal((await running).error.type,'RuntimeStartup');
  const retry=py.retryPython();workers[1].emit({type:'ready',version:'ok'});await retry;
  assert.equal(py.py.status,'ready');
});
} finally {await unlink(generated);}
