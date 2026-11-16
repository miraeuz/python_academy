"""Load authored exercises and their fixed grading examples."""
import ast
import json
from html import escape
from pathlib import Path
from textwrap import indent

ROOT=Path(__file__).parent
TOPICS={
 '4.5':'','4.7':'','5.8':'','10.1':'from pathlib import PurePosixPath as Path',
 '10.5':'import csv\nfrom io import StringIO','10.6':'import json',
 '10.8':'from datetime import date, timedelta','10.14':'import math',
 '10.15':'import re','10.17':'from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR\nfrom fractions import Fraction'}
PROFILES={'grid': ('n, m', 'n va m butun sonlar (0..12). Sonlarni alohida qatordan oʻqing.'),
 'text': ('s', 's bitta satr. Boʻsh satr ham mumkin.'),
 'nat': ('n', 'n butun son (0..16). Rekursiv yechim yozing.'),
 'seq': ('a', 'a — koʻpi bilan 30 ta butun sonli roʻyxat. Rekursiyadan foydalaning.'),
 'recstr': ('s', 's koʻpi bilan 30 belgili satr. Rekursiyadan foydalaning.'),
 'path': ('s', 's — POSIX yoʻli, ajratkich /. Fayl tizimiga murojaat qilmay, yoʻl matnini tahlil qiling.'),
 'csv': ('matn',
         'CSV matni vergul bilan ajratilgan. Birinchi qator kod,guruh,son sarlavhasi. Kod va guruh matn, son butun. '
         'Sarlavha doim bor. Qatorlar kelish tartibida.'),
 'json': ('matn',
          'JSON matni obyektlar roʻyxatini beradi. Har obyekt nom (satr), ball (butun), faol (boolean) maydonlariga '
          'ega. Roʻyxat boʻsh boʻlishi mumkin.'),
 'date': ('s', 's — haqiqiy YYYY-MM-DD sana (2000..2099).'),
 'days': ('a, b', 'a va b — haqiqiy YYYY-MM-DD sanalar (2000..2099), istalgan tartibda.'),
 'num': ('a, b', 'a va b musbat butun sonlar (1..20).'),
 'rat': ('a, b', 'a butun son (−100..100), b musbat butun son (1..20). Kasrni aniq hisoblang.'),
 'decimal': ('s',
             's — oʻnlik sonning nuqtali yozuvi (−1000..1000, koʻpi bilan toʻrt kasr xonasi). Decimal(s) bilan '
             'oʻqing.'),
 'rx': ('s', 's — bir satrlik matn. Raqam deyilganda ASCII 0..9 nazarda tutiladi.')}
def entries():
    for topic,imports in TOPICS.items():
        lines=(ROOT/(topic+'.txt')).read_text().splitlines()
        assert len(lines)==30,(topic,len(lines))
        for i,line in enumerate(lines,1):
            title,profile,prompt,source,gold=line.split(' :: ')
            args,contract=PROFILES[profile]
            body=source.replace('~','\n')
            program=topic.startswith('4.')
            prefix={'csv':'rows=list(csv.DictReader(StringIO(matn)))','json':'rows=json.loads(matn)','path':'p=Path(s)','date':'d=date.fromisoformat(s)','days':'start=date.fromisoformat(a)\nend=date.fromisoformat(b)','rat':'x=Fraction(a,b)','decimal':'x=Decimal(s)'}.get(profile,'')
            body='\n'.join(v for v in (imports,prefix,body) if v)
            name='yechim'
            signature=f'def {name}({args}):'
            if program:
                reads='\n'.join(v+'='+('input()' if v=='s' else 'int(input())') for v in args.split(', '))
                solution=reads+'\n'+body
            else: solution=signature+'\n'+indent(body,'    ')
            task=dict(id=f'practice30-{topic}-d{i:02}',topic=topic,lv=1+(i-1)//10,collection='practice30',kind='prog' if program else 'func',title=title,prompt=('<code>'+escape(signature[4:-1])+'</code>. ' if not program else '')+escape(prompt+' '+contract),solution=solution,starter='# Kodingizni yozing\n' if program else signature+'\n    pass\n',files=[],hint=None)
            if not program:task['name']=name
            yield task,ast.literal_eval(gold)
def load():
    fixtures=json.loads((ROOT/'fixtures.json').read_text())
    tasks=[]
    for task,gold in entries():
        cases=fixtures[task['id']]
        assert len(cases)==4
        assert cases[0]['expect']==(str(gold)+'\n' if task['kind']=='prog' else repr(gold)),task['id']
        tasks.append(dict(task,tests=cases))
    return tasks
