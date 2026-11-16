"""Construct gradeable class exercises with explicit public method contracts."""
from pathlib import Path
from textwrap import indent
from html import escape
import json

ROOT=Path(__file__).parent
def method(name,body,decorator=''):
    prefix='@'+decorator+'\n' if decorator else ''
    return prefix+'def '+name+':\n'+indent(body.replace('~','\n'),'    ')
def entries():
    specials={'eq':'__eq__(self, other)','lt':'__lt__(self, other)','str':'__str__(self)','repr':'__repr__(self)',
              'in':'__contains__(self, k)','get':'__getitem__(self, k)','add':'__add__(self, other)','sub':'__sub__(self, other)',
              'call':'__call__(self, k)','len':'__len__(self)','iter':'__iter__(self)','bool':'__bool__(self)','mul':'__mul__(self, k)'}
    for p in sorted(ROOT.glob('*.txt')):
        rows=p.read_text().splitlines()
        assert len(rows)==30
        for i,row in enumerate(rows,1):
            fields=row.split('|')
            topic=p.stem
            count=topic in ('8.3','8.4','8.5')
            title,mode=fields[:2]
            kind=fields[2] if count else mode
            prompt,body,*extra=fields[3:] if count else fields[2:]
            prefix=[]
            defs=[]
            if topic=='8.1':
                defs.append(('hisob(self, k)' if mode=='m' else 'hisob(self)',body,''))
                prompt='Model() yarating. Chaqiruvchi v atributini beradi. hisob metodi: '+prompt
            elif topic=='8.2':
                param={'default':'x, k=2','pair':'x, k','bag':'x=None'}.get(mode,'x')
                defs.append(('__init__(self, '+param+')',body,''))
                if extra:defs.append(('yoz(self, k)',extra[0],''))
            elif topic=='8.3':
                if mode=='shared':
                    prefix=['tarif = '+kind]
                    defs=[('hisob(self, x)',body,'')]
                    prompt='Model.tarif dastlab '+kind+'. hisob(x) joriy tarifni ishlatsin. '+prompt
                elif mode=='counter':
                    prefix=['hisob = 0']
                    defs=[('__init__(self, x)',body,'')]
                elif mode=='factory':
                    defs=[('__init__(self, v)','self.v=v',''),('yarat(cls, x)',body,'classmethod')]
                else:defs=[('hisob(x)',body,'staticmethod')]
            else:
                defs=[('__init__(self, v)','self.v=v',''),(specials[mode],body,'')]
                if mode in ('eq','lt','add','sub'):
                    nm,b,d=defs[-1];defs[-1]=(nm,'if not isinstance(other,Model): return NotImplemented~'+b,d)
                    prompt+=' Boshqa turdagi operand uchun metod NotImplemented qaytarsin.'
            def render(starter):
                code=prefix+[method(name,('pass' if starter and not (name=='__init__(self, v)' and topic!='8.2') else b),d) for name,b,d in defs]
                return 'class Model:\n'+indent('\n\n'.join(code),'    ')+'\n'
            yield dict(id=f'practice30-{topic}-o{i:02}',topic=topic,kind='func',name='Model',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(prompt),solution=render(False),starter=render(True),files=[],hint=None),mode,kind
def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=cases[t['id']]) for t,_,_ in entries()]
