"""Build function, generator, debugging and decorator exercises from lesson files."""
import json
from pathlib import Path
from textwrap import indent
from html import escape

ROOT=Path(__file__).parent
PARAM={'digits':'s','err':'e','errs':'a','trace':'s','strs':'a','ab':'a, b'}
def entries():
    for p in sorted(ROOT.glob('*.txt')):
        lines=p.read_text().splitlines()
        assert len(lines)==30
        for i,line in enumerate(lines,1):
            title,kind,prompt,body,*broken=line.split('|')
            if p.stem=='5.11':
                state=''
                if body.startswith('STATE:'):
                    state,body=body[6:].split('~',1)
                    state='    '+state+'\n'
                sig='def yechim(f):'
                head=sig+'\n'+state+'    def qobiq(*args, **kwargs):\n'
                solution=head+indent(body.replace('~','\n'),'        ')+'\n    return qobiq'
                starter=sig+'\n    def qobiq(*args, **kwargs):\n        pass\n    return qobiq'
                prompt+=' yechim(f) dekoratorini yozing. Qobiq asl funksiyaga barcha argumentlarni uzatsin.'
            else:
                sig='def yechim('+PARAM.get(kind,kind)+'):'
                solution=sig+'\n'+indent(body.replace('~','\n'),'    ')
                starter=sig+'\n'+indent((broken[0] if broken else 'pass').replace('~','\n'),'    ')
                if p.stem=='5.9': prompt+=' Generator funksiyasini yozing.'
                if p.stem=='5.10': prompt+=' Boshlangʻich kodni tuzating.'
                if kind=='n': prompt+=' n — manfiy boʻlmagan butun son.'
                if kind=='err': prompt+=' e — tayyor istisno obyekti.'
            yield dict(id=f'practice30-{p.stem}-r{i:02}',topic=p.stem,kind='func',name='yechim',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(prompt)+' <code>'+escape(sig[4:-1])+'</code>.',starter=starter+'\n',solution=solution+'\n',hint=None,files=[]),kind
def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=cases[t['id']]) for t,_ in entries()]
