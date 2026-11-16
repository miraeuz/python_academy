"""Validate additions through the application's actual judge, not a duplicate checker."""
import importlib.util,json,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('academy_harness',root/'public/harness.py')
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
tasks=json.loads((root/'src/data/practical.json').read_text())
course=json.loads((root/'src/data/course.json').read_text())
topics={t['id'] for s in course['sections'] for t in s['topics']}
count=0
for t in tasks:
 assert t['topic'] in topics,t['topic']
 if t['kind']=='quiz': continue
 judge=h.check_program if t['kind']=='prog' else h.check_function
 result=json.loads(judge(t['solution'],json.dumps(t['tests']),json.dumps(t.get('files',[]))))
 assert not result['error'] and len(result['results'])==len(t['tests']),t['id']
 assert all(x['ok'] for x in result['results']),(t['id'],result)
 count+=len(result['results'])
print(f'Application judge: {count} cases PASS')

# New topic sets must remain real additions with three distinct inputs minimum.
from collections import Counter
new=[t for t in tasks if t.get('collection')=='practice30']
assert Counter(t['topic'] for t in new)=={topic:30 for topic in topics}
for topic in {t['topic'] for t in new}:
 assert Counter(t['lv'] for t in new if t['topic']==topic)=={1:10,2:10,3:10}
for t in new:
 assert len(t['tests'])>=3
 key='call' if t['kind']=='func' else 'stdin'
 assert len({c[key] for c in t['tests']})==len(t['tests'])
 # A solution hard-coded to the visible first example must not earn a pass.
 constant='print('+repr(t['tests'][0]['expect'])+',end="")'
 judge=h.check_program
 if t['kind']=='func':
  constant='def '+t['name']+'(*args):\n    return '+t['tests'][0]['expect']
  judge=h.check_function
 result=json.loads(judge(constant,json.dumps(t['tests']),"[]"))
 assert not all(r['ok'] for r in result['results']),t['id']
print(f"New topic sets: {len(new)} tasks, {sum(len(t['tests']) for t in new)} distinct-input cases; first-example-only answers rejected")
