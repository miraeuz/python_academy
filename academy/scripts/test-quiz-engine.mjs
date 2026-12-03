import assert from 'node:assert/strict';
import fs from 'node:fs';
import ts from 'typescript';
const source = fs.readFileSync('src/lib/quiz-engine.ts', 'utf8');
const js = ts.transpileModule(source, {compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ES2022}}).outputText;
const {gradeQuiz, correctResponse, emptyResponse, readQuizDraft, readyToCheck} = await import('data:text/javascript;base64,' + Buffer.from(js).toString('base64'));
const bank = [...JSON.parse(fs.readFileSync('src/data/course.json')).sections.flatMap(s=>s.topics.flatMap(t=>t.ex)), ...JSON.parse(fs.readFileSync('src/data/practical.json'))].filter(e=>e.kind==='quiz');
let checks=0;
for (const e of bank) {
  const right=correctResponse(e);
  assert(gradeQuiz(e,right), `${e.id} correct rejected`); checks++;
  assert(!gradeQuiz(e,emptyResponse(e)), `${e.id} blank accepted`); checks++;
  assert.deepEqual(readQuizDraft(e,'broken'),emptyResponse(e)); checks++;
  assert(!gradeQuiz(e,{...right,selected:[-1]})); checks++;
  assert.deepEqual(readQuizDraft(e,JSON.stringify({v:1,mode:e.mode??'single',response:right})),right);checks++;
  if(e.mode==='multiple') {
    assert(!gradeQuiz(e,{...right,selected:right.selected.slice(0,1)}));
    assert(!gradeQuiz(e,{...right,selected:e.options.map((_,i)=>i)}));
    assert(!gradeQuiz(e,{...right,selected:[right.selected[0],right.selected[0]]}));checks+=3;
  } else if(e.mode==='output') {
    assert(gradeQuiz(e,{...right,text:right.text.replace(/\n/g,'\r\n')+'\r\n'}));
    assert(!gradeQuiz(e,{...right,text:right.text+' '}));
    assert(!gradeQuiz(e,{...right,text:' '+right.text}));checks+=3;
  } else if(e.mode==='order') {
    for(const order of e.validOrders){assert(gradeQuiz(e,{...right,order}));checks++;}
    assert(!gradeQuiz(e,{...right,order:e.items.map(()=>0)}));checks++;
  } else if(e.mode==='single'||e.mode==='true_false') {
    const max=e.mode==='single'?e.options.length:2;
    for(let i=0;i<max;i++){assert.equal(gradeQuiz(e,{...right,selected:[i]}),right.selected.includes(i));checks++;}
  }
}
console.log(`${checks} grading, malformed draft, whitespace, exact-match and ordering assertions passed (${bank.length} questions)`);

const blankLineCase = {...bank.find(e=>e.mode==='output'), accepted:['x\n']};
assert(gradeQuiz(blankLineCase,{...emptyResponse(blankLineCase),text:'x\n'}));
assert(gradeQuiz(blankLineCase,{...emptyResponse(blankLineCase),text:'x\n\n'}));
assert(!gradeQuiz(blankLineCase,{...emptyResponse(blankLineCase),text:'x'}));
console.log('3 terminal blank-line regression assertions passed');
