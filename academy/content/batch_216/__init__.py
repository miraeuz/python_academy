"""Chapter workbooks, with fixed grading cases."""
import json
from pathlib import Path
from html import escape
from textwrap import indent

ROOT=Path(__file__).parent
profiles={
 'ab':('a, b','a va b 1..100 oraligʻidagi butun sonlar.'),
 'abc':('a, b, c','a, b, c — 0..100 oraligʻidagi butun sonlar.'),
 'n':('n','n — 0..20 oraligʻidagi butun son.'),
 'arr':('a','a — butun sonlar roʻyxati.'),
 'mat':('m','m — butun sonli toʻgʻri toʻrtburchak jadval. Kamida bir satr va bir ustun bor.'),
 'str':('s','s — bitta satr.'),
 'pair':('a, b','a va b — butun sonlar roʻyxatlari.'),
 'date':('s','s — haqiqiy YYYY-MM-DD sana, yil 2000..2099.'),
 'days':('a, b','a va b — haqiqiy ISO sanalar, yil 2000..2099.'),
}
def entries():
    for path in sorted(ROOT.glob('*.txt')):
        lines=path.read_text().splitlines()
        assert len(lines)==30,path
        for i,line in enumerate(lines):
            title,profile,prompt,body=line.split('|',3)
            args,contract=profiles[profile]
            prefix={'date':'from datetime import date, timedelta\nd=date.fromisoformat(s)\n','days':'from datetime import date, timedelta\nstart=date.fromisoformat(a)\nend=date.fromisoformat(b)\n'}.get(profile,'')
            if path.stem=='10.18': prefix='import calendar\n'+prefix
            if path.stem=='10.16': prefix='import itertools as it\n'+prefix
            sig='def yechim('+args+'):'
            src=prefix+body.replace('~','\n')
            yield dict(id=f'practice30-{path.stem}-e{i+1:02}',topic=path.stem,kind='func',collection='practice30',lv=1+i//10,title=title,name='yechim',prompt='<code>'+escape(sig[4:-1])+'</code>. '+escape(prompt+' '+contract),solution=sig+'\n'+indent(src,'    '),starter=sig+'\n    pass\n',hint=None,files=[]),profile

def load():
    data=json.loads((ROOT/'cases.json').read_text())
    return [dict(task,tests=data[task['id']]) for task,_ in entries()]
