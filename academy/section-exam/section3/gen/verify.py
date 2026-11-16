from build import R,banks,inventory,allowed,run,shape
from collections import Counter
from pathlib import Path
import json
keys=set();report=[]
for mode,b in banks.items():
    qs=b['questions'];ps=b['practical_problems']
    assert Counter(q['part'] for q in qs)=={1:100,2:100} if mode=='exam' else Counter(q['part'] for q in qs)=={1:30,2:30}
    assert len(ps)==(20 if mode=='exam' else 6)
    lookup={q['id']:q for q in qs}
    assert len(lookup)==len(qs)
    for q in qs:
        key=shape(q['code']);assert key not in keys;keys.add(key);assert allowed(q['code'])
        opts=q['options'];assert len({o['text'] for o in opts})==len(opts)
        if opts:assert all(a in {o['id'] for o in opts} for a in q['answer'])
    for p in ps:
        assert sum(t['hidden'] for t in p['tests'])>=2 and len(p['tests'])>=4
        assert allowed(p['reference_solution'])
        for t in p['tests']:assert run(p['reference_solution'],t['input']).rstrip()==t['output'].rstrip()
    gaps=[c for cs in inventory.values() for c in cs if not any(c['id'] in q['concepts'] for q in qs)];assert not gaps,gaps
    b['meta']['verified']=True;(R/'bank'/f'{mode}.json').write_text(json.dumps(b,ensure_ascii=False,indent=2))
    report.append(f'{mode}: {len(qs)} questions; {len(ps)} practicals; {sum(len(p["tests"]) for p in ps)} executed practical test cases; 0 unmapped inventory entries')
report.append('ALL CHECKS PASSED');(R/'verification.log').write_text('\n'.join(report)+'\n')
