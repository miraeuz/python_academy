"""Topic-aligned function workbooks. Grading examples are frozen in cases.json."""
import json
from pathlib import Path
from html import escape
from textwrap import indent

ROOT = Path(__file__).parent
def entries():
    for path in sorted(ROOT.glob('*.txt')):
        lines = path.read_text().splitlines()
        assert len(lines) == 30, path
        for i,line in enumerate(lines):
            title, profile, args, prompt, body, anchor = line.split(' :: ')
            signature = f'def yechim({args}):'
            yield dict(id=f'practice30-{path.stem}-f{i+1:02}',topic=path.stem,kind='func',
                name='yechim',collection='practice30',lv=1+i//10,title=title,
                prompt=escape(prompt)+' <code>'+escape(signature[4:-1])+'</code>.',
                starter=signature+'\n    pass\n',solution=signature+'\n'+indent(body.replace('~','\n'),'    ')+'\n',
                hint=None,files=[]),profile,anchor
def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(task,tests=cases[task['id']]) for task,_,_ in entries()]
