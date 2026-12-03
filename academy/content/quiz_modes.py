"""Deterministic question formats; reuses taught material and retains existing IDs.
Ordering tasks enumerate every permutation; every valid output-equivalent order is accepted.
"""
import ast
import copy
import hashlib
import html
import itertools
import random
import re
from collections import Counter


def rng(key):
    return random.Random(int(hashlib.sha256(key.encode()).hexdigest()[:12], 16))


def plain(s):
    return html.unescape(re.sub('<[^>]+>', '', s))


def ordered_task(topic, predictions, run):
    for source in predictions:
        code = source['code']
        try:
            tree = ast.parse(code)
        except SyntaxError:
            continue
        if not 2 <= len(tree.body) <= 5:
            continue
        if any(not isinstance(n, (ast.Assign, ast.Expr, ast.AugAssign)) or n.lineno != n.end_lineno for n in tree.body):
            continue
        banned = (ast.Import, ast.ImportFrom, ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp, ast.NamedExpr)
        if any(isinstance(n, banned) for n in ast.walk(tree)):
            continue
        if any(isinstance(n, ast.Call) and not (isinstance(n.func, ast.Name) and n.func.id in {'print', 'str', 'int', 'float', 'len', 'abs', 'round', 'bool'}) for n in ast.walk(tree)):
            continue
        lines = [ast.get_source_segment(code, n) for n in tree.body]
        if len(set(lines)) != len(lines):
            continue
        target, error = run('\n'.join(lines))
        if error or not target.strip():
            continue
        shuffled = list(lines)
        rng(source['id'] + '-order').shuffle(shuffled)
        valid = []
        for perm in itertools.permutations(range(len(lines))):
            out, err = run('\n'.join(shuffled[i] for i in perm))
            if not err and out == target:
                valid.append(list(perm))
        if not valid or len(valid) == len(list(itertools.permutations(lines))):
            continue
        # Never start with an already correct order.
        if list(range(len(lines))) in valid:
            shuffled.reverse()
            valid = [[len(lines)-1-i for i in perm] for perm in valid]
        if list(range(len(lines))) in valid:
            continue
        return dict(id=f"{topic['id']}.order-v1", kind='quiz', collection='quiz-formats-v1', mode='order', lv=2,
                    q='Kod qatorlarini berilgan natija chiqadigan tartibga keltiring.',
                    code=None, options=['Tartiblash', 'Tekshirish'], answer=0, mono=True,
                    items=shuffled, validOrders=valid, targetOutput=target.rstrip('\n'), sourceId=source['id'],
                    why='Qatorlar yuqoridan pastga bajariladi. Oʻzgaruvchi ishlatilishidan oldin qiymat olishi kerak. Bir xil toʻgʻri natija beradigan barcha tartiblar qabul qilinadi.')
    return None


def enrich(topic, run):
    originals = copy.deepcopy([e for e in topic['ex'] if e['kind'] == 'quiz'])
    predictions = [e for e in originals if e.get('code') and e['q'] == 'Bu kod nima chiqaradi?']
    pindex = {e['id']: i for i, e in enumerate(predictions)}
    for e in topic['ex']:
        if e['kind'] != 'quiz':
            continue
        e['mode'] = 'single'
        index = pindex.get(e['id'])
        correct = e['options'][e['answer']]
        if index in (1, 3):
            e['mode'] = 'true_false'
            truth = (int(topic['id'].split('.')[1]) + index // 2) % 2 == 0
            e['statement'] = correct if truth else next(x for x in e['options'] if x != correct)
            e['truth'] = truth
            e['prompt'] = 'Quyidagi kod aynan koʻrsatilgan natijani chiqaradi. Rostmi yoki yolgʻonmi?'
        elif index in (2, 4, 6) and '⚠' not in correct and correct:
            e['mode'] = 'output'
            output, error = run(e['code'])
            assert not error, e['id']
            e['accepted'] = [output[:-1] if output.endswith('\n') else output]
            e['prompt'] = 'Kod natijasini yozing. Har bir chiqarilgan qatorni alohida qatorda kiriting.'
        elif index is None and re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]{0,30}|[0-9]+|#[!]?|//|\*\*', correct):
            e['mode'] = 'input'
            e['accepted'] = [correct]
    # Consolidation: four original questions, with two correct and two incorrect pairings.
    # Original references make all derived keys independently auditable.
    candidates = [e for e in originals if not e.get('code')]
    candidates += sorted(predictions, key=lambda e: len(e['code']))
    if len(candidates) >= 4:
        chosen = candidates[:4]
        truth_flags = [True, False, True, False]
        rng(topic['id'] + '-truth').shuffle(truth_flags)
        entries = []
        for e, truth in zip(chosen, truth_flags):
            value = e['options'][e['answer']] if truth else next(v for i, v in enumerate(e['options']) if i != e['answer'])
            entries.append(dict(title=plain(e['q']), code=e['code'], value=value, sourceId=e['id'], correct=truth, correctValue=e['options'][e['answer']]))
        rng(topic['id'] + '-multi').shuffle(entries)
        options = [e['title'] + '\n' + (e['code'] + '\n' if e['code'] else '') + 'Javob: ' + e['value'] for e in entries]
        topic['ex'].append(dict(id=f"{topic['id']}.multi-v1", kind='quiz', collection='quiz-formats-v1', mode='multiple', lv=2,
            q='Mavzuni takrorlash: toʻgʻri javob berilgan barcha juftliklarni belgilang.', code=None,
            options=options, answer=next(i for i,e in enumerate(entries) if e['correct']),
            answers=[i for i,e in enumerate(entries) if e['correct']], pairs=entries, mono=False,
            why='Har bir savol va unga berilgan javobni alohida tekshiring. Faqat barcha toʻgʻri juftliklar belgilanib, xato juftliklar belgilanmaganda javob qabul qilinadi.'))
    order = ordered_task(topic, predictions, run)
    if order:
        topic['ex'].append(order)
    # Stable instructional rank, independent of IDs and saved completion records.
    rank = {'single': 0, 'true_false': 1, 'input': 2, 'output': 2, 'multiple': 3, 'order': 4}
    questions = [e for e in topic['ex'] if e['kind'] == 'quiz']
    for i, e in enumerate(sorted(questions, key=lambda e: (e['lv'], rank[e['mode']]))):
        e['studyOrder'] = i
