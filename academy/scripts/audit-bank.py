"""Audit the shipped banks, including output-prediction questions."""
import json
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'content'))
from build import shown_output, H
data = json.loads((root/'src/data/course.json').read_text())
core = [e for s in data['sections'] for t in s['topics'] for e in t['ex']]
extra = json.loads((root/'src/data/practical.json').read_text())
questions = [e for e in core+extra if e['kind']=='quiz']
predictions = 0
for e in questions:
    opts = e['options']
    assert e['q'].strip() and len(opts)>=2 and len(set(opts))==len(opts), e['id']
    assert type(e['answer']) is int and 0<=e['answer']<len(opts), e['id']
    if e.get('code') and e['q']=='Bu kod nima chiqaradi?':
        assert opts[e['answer']]==shown_output(e['code']), e['id']
        predictions += 1
for wrong,expected in [(True,1.0),('1',1.0),({'x': True},{'x':1})]:
    assert not H['_same'](wrong,expected)
print(f'{len(questions)} questions checked, {predictions} predicted outputs reproduced')
# Independent examples with hand-calculated answers, outside the grading fixtures.
anchors = {
    '10.16': (([4,1,4],),[[4,1],[1,4]]),
    '10.18': (('2000-02-29',),29),
    '14.1': ((40,25),'50.00'),
    '14.2': ((4,3,4),'BIR'),
    '14.3': ((3,),21),
    '14.4': (([[0,4],[-3,9]],),-3),
    '14.5': (('  Ali Vali  ',),'Ali Vali'),
    '14.6': (([-2,7,3],),8),
    '14.9': (([8,4,4],[4,6,8]),[4,8]),
    '14.10': (('2024-12-31',),2024),
}
by_id = {e['id']:e for e in extra}
for topic,(args,expected) in anchors.items():
    env = {}
    exec(by_id[f'practice30-{topic}-e01']['solution'],env)
    assert env['yechim'](*args)==expected, topic
print('10 independent lesson examples passed')
