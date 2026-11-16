"""Ten authored collections of short console-program problems.

Each entry has a statement, an executable solution and a hand-checked example.
All four grading fixtures are pinned so editing a solution cannot silently change its answers.
"""
from pathlib import Path
import json
from html import escape
from ast import literal_eval

TASKS=[]
ROOT=Path(__file__).parent
fixtures=json.loads((ROOT/'fixtures.json').read_text())
domains={'i':'butun son −100..100','n':'butun son 0..100','p':'butun son 1..100','b':'0 yoki 1','h':'soat 0..23','s':'bitta satr','w':'boʻsh boʻlmagan satr'}

def load(path):
    rows=[line for line in path.read_text().splitlines() if line.strip() and not line.startswith('#')]
    assert len(rows)==30,(path,len(rows))
    topic=path.stem.replace('_','.')
    for pos,row in enumerate(rows,1):
        title,params,prompt,body,gold=row.split(' :: ')
        args=[token.split(':') for token in params.split()]
        given,want=literal_eval(gold)
        assert len(given)==len(args)
        statements=body.split(' ;; ')
        code='\n'.join(statements[:-1]+['print('+statements[-1]+')']).replace('~','\n')
        setup='\n'.join(name+'='+('input()' if t in ('w','s') else 'int(input())') for name,t in args)
        identifier=f'practice30-{topic}-c{pos:02}'
        tests=fixtures[identifier]
        assert len(tests)==4 and len({case['stdin'] for case in tests})==4, identifier
        assert tests[0]=={'stdin':'\n'.join(map(str,given))+'\n','expect':str(want)+'\n'}, identifier
        contract='Har bir qiymat alohida qatorda, quyidagi tartibda beriladi: '+', '.join(f'{name} ({domains[t]})' for name,t in args)+'.'
        TASKS.append(dict(id=identifier,topic=topic,lv=1+(pos-1)//10,collection='practice30',kind='prog',title=title,prompt='<p>'+escape(prompt)+'</p><p>'+escape(contract)+'</p>',solution=setup+'\n'+code,starter='# Yechimingizni yozing\n',files=[],hint=None,tests=tests))
for file in sorted(Path(__file__).parent.glob('*.txt')): load(file)
