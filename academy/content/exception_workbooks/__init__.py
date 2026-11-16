"""Lesson-specific exercise builders for exception handling and cleanup."""
from pathlib import Path
from textwrap import indent
from html import escape
import json
import re

ROOT = Path(__file__).parent
def entries():
    for path in sorted(ROOT.glob('*.txt')):
        lines=path.read_text().splitlines()
        assert len(lines)==30
        for i,line in enumerate(lines,1):
            title,profile,prompt,*parts=line.split('|')
            topic=path.stem
            sig='def yechim(x):'
            prefix=''
            if topic=='7.4':
                sig='def yechim(x, jurnal):'
                operation,fallback,cleanup=parts
                cleanup,_,before=cleanup.partition(';PRE:')
                code='ok=False\nsabab=None\ntry:\n    natija='+operation+'\n    ok=True\nexcept (ValueError,TypeError,ZeroDivisionError,IndexError,KeyError,AttributeError) as e:\n    sabab=type(e).__name__\n    natija='+fallback+'\nfinally:\n    '+cleanup
                if before: code=before+'\n'+code
                if profile=='rows':
                    body='out=[]\nfor i,v in enumerate(x,1):\n'+indent(code+'\n'+'out.append(natija)','    ')+'\nreturn out'
                    prompt+=' Roʻyxatdagi har yozuv uchun alohida try/finally ishlating. Natijalar roʻyxatini qaytaring. i — 1 asosli indeks.'
                else:
                    body=code+'\nreturn natija'
                prompt+=' Tayyor jurnal roʻyxatiga finally ichida quyidagi yakuniy amalni bajaring: '+cleanup+'. ok — amal muvaffaqiyati, sabab — istisno nomi yoki None, natija — hisob javobi.'
            elif topic=='7.5':
                prefix='from io import StringIO\n\n'
                sig='def yechim(oqim):'
                body='with oqim as f:\n'+indent(parts[0].replace('~','\n'),'    ')
                prompt+=' Tayyor StringIO oqimini with orqali oching. Funksiya tugaganda oqim yopilgan boʻlsin.'
            else:
                body=parts[0].replace('~','\n')
                if topic=='7.6':
                    classes=sorted(set(re.findall(r'raise (\w+Xatosi)\(',body)))
                    prefix=''.join('class '+c+'(ValueError):\n    pass\n\n' for c in classes)
                    if classes:prompt+=' Boshlangʻich koddagi maxsus istisno sinflaridan foydalaning.'
            files=[]
            if topic=="7.6" and " from e" in body:
                files=[dict(name="sabab_tekshiruvi.py",code="def sabab(fun, x):\n    try:\n        fun(x)\n    except Exception as e:\n        return type(e).__name__, type(e.__cause__).__name__\n")]
                prefix="from sabab_tekshiruvi import sabab\n"+prefix
            solution=prefix+sig+'\n'+indent(body,'    ')+'\n'
            yield dict(id=f'practice30-{topic}-h{i:02}',topic=topic,kind='func',name='yechim',collection='practice30',
                lv=1+(i-1)//10,title=title,prompt=escape(prompt)+' <code>'+escape(sig[4:-1])+'</code>.',
                starter=prefix+sig+'\n    pass\n',solution=solution,files=files,hint=None),profile

def load():
    data=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=data[t['id']]) for t,_ in entries()]
