"""Independent checks for every shipped format and every accepted ordering."""
import ast
from collections import Counter
import itertools
import json
from pathlib import Path
import sys
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'content'))
from build import run, shown_output
course = json.loads((root / 'src/data/course.json').read_text())
counts = Counter()
checked = 0
ids = set()
for section in course['sections']:
    for topic in section['topics']:
        bank = {e['id']: e for e in topic['ex']}
        questions = [e for e in topic['ex'] if e['kind'] == 'quiz']
        assert sorted(e['studyOrder'] for e in questions) == list(range(len(questions)))
        for e in topic['ex']:
            assert e['id'] not in ids, e['id']
            ids.add(e['id'])
        for e in questions:
            mode = e['mode']; counts[mode] += 1
            assert len(set(e['options'])) == len(e['options']), e['id']
            if e.get('code') and e['q'] == 'Bu kod nima chiqaradi?':
                assert shown_output(e['code']) == e['options'][e['answer']], e['id']
            if mode == 'true_false':
                assert e['truth'] == (e['statement'] == shown_output(e['code'])), e['id']
            if mode == 'input':
                assert e['accepted'] == [e['options'][e['answer']]], e['id']
            if mode == 'output':
                output, error = run(e['code'])
                assert not error
                assert e['accepted'] == [output[:-1] if output.endswith('\n') else output], e['id']
            if mode == 'multiple':
                expected = []
                for i, pair in enumerate(e['pairs']):
                    original = bank[pair['sourceId']]
                    assert pair['code'] == original['code']
                    correct = original['options'][original['answer']]
                    if original['code'] and original['q'] == 'Bu kod nima chiqaradi?':
                        assert correct == shown_output(original['code'])
                    if pair['value'] == correct:
                        expected.append(i)
                assert expected == e['answers'] and len(expected) == 2, e['id']
            if mode == 'order':
                source = bank[e['sourceId']]['code']
                tree = ast.parse(source)
                assert Counter(e['items']) == Counter(ast.get_source_segment(source, node) for node in tree.body)
                target, err = run(source)
                assert not err and e['targetOutput'] == target.rstrip('\n')
                accepted = []
                for perm in itertools.permutations(range(len(e['items']))):
                    output, error = run('\n'.join(e['items'][i] for i in perm))
                    checked += 1
                    if not error and output == target:
                        accepted.append(tuple(perm))
                assert set(accepted) == {tuple(a) for a in e['validOrders']}, e['id']
                assert tuple(range(len(e['items']))) not in accepted
                assert len(accepted) > 0
print('Formats:', dict(counts))
print(f'{sum(counts.values())} question keys checked; {checked} order permutations executed')
print('ALL QUIZ FORMAT CHECKS PASSED')
