"""Runnable package, inspection, command-line and directory exercises."""
from html import escape
from pathlib import Path
import json
import re
from textwrap import indent

ROOT = Path(__file__).parent

def file(name,code=''):
    return dict(name=name,code=code)

catalog = [
    file('savdo/__init__.py'), file('savdo/katalog/__init__.py'),
    file('savdo/katalog/tovar.py',"def nom(k):\n    return {'A':'anor','B':'behi','C':'choy'}[k]\n\ndef narx(k):\n    return {'A':3,'B':2,'C':6}[k]\n")
]
station = [
    file('stansiya/__init__.py'),file('stansiya/ish/__init__.py'),
    file('stansiya/sozlama.py','MEYOR = 5\n'),
    file('stansiya/ish/sensor.py','def tuzat(x):\n    return x - 2\n')
]
devices = [file('qurilmalar.py',"""class Oddiy:
    pass

class Sensor:
    def count(self):
        return 2
    def start(self):
        return 'ok'

class Motor:
    def start(self):
        return 'ok'
    def stop(self):
        return 'ok'

def qurilma(i):
    sinflar = [Sensor, Oddiy, Motor, Oddiy, Sensor]
    maydonlar = [
        {'name':'T1','level':6,'cfg_temp':6,'_id':3},
        {},
        {'mode':'tez','cfg_name':'z','level':False,'_a':2},
        {'name':'','mode':'','cfg_name':'G','count':7,'stop':'off'},
        {'name':'abc','mode':'abc','level':-1,'cfg_x':4},
    ]
    obj = sinflar[i]()
    vars(obj).update(maydonlar[i])
    return obj
""")]
folders = [file('papkalar.py',"""from pathlib import Path

def tayyor():
    for d in ('A/hisobot','B','C/qavat/ich','D/natija','E/natija/kun'):
        Path(d).mkdir(parents=True, exist_ok=True)
tayyor()
""")] + [file(name,code) for name,code in [
    ('A/a.txt','abc'),('A/a.csv','7'),('A/x.tmp','a'),('A/hisobot/a.txt','hello'),
    ('C/qavat/ich/x.csv',''),('C/qavat/a.txt','hello'),('C/qavat/ich/a.txt','abc'),
    ('C/qavat/ich/q.tmp','keep'),('C/readme',''),('D/a.txt',''),('D/x.csv',''),
    ('E/a.tmp','x'),('E/z.tmp','y'),('E/natija/a.txt','y')
]]
mutations = {
    'CREATE':"dest = root / 'hisobot'\nold = dest.is_dir()\ndest.mkdir(exist_ok=True)\nreturn not old",
    'NEST':"dest = root / 'natija' / 'kun'\ncount = int(dest.parent.is_dir()) + int(dest.is_dir())\ndest.mkdir(parents=True, exist_ok=True)\nreturn count",
    'COPY':"source = root / 'a.txt'\nif not source.is_file():\n    return None\nfrom shutil import copyfile\ndest = root / 'nusxa.dat'\ncopyfile(source, dest)\nreturn dest.stat().st_size",
    'DELETE':"paths = sorted(p for p in root.glob('*.tmp') if p.is_file())\nfor path in paths:\n    path.unlink()\nreturn [p.name for p in paths]",
}

def entries():
    for p in sorted(ROOT.glob('*.txt')):
        for i,row in enumerate(p.read_text().splitlines(),1):
            title,task,expr=row.split('|')
            topic=p.stem
            name='hisob'
            kind='func'
            if topic=='9.3':
                files=catalog
                intro='savdo/katalog/tovar.py ichidagi nom(k) va narx(k) funksiyalaridan foydalaning. hisob(a) ga (kod, dona) juftliklari beriladi. Kod A, B yoki C, dona nomanfiy. Satr qiymati — birlik narxi × dona.'
                starter='def hisob(a):\n    pass'
                head='from savdo.katalog.tovar import nom, narx\n\ndef hisob(a):\n'
                body=('v = [narx(k)*n for k,n in a]\n' if re.search(r'\bv\b',expr) else '')+'return '+expr
            elif topic=='9.4':
                files=station
                intro='Tahrirlanadigan fayl stansiya.ish paketi kontekstida ishlaydi. Boshlang‘ich __package__ satrini saqlang. Joriy paketdagi sensor modulidan tuzat(x), ota paketdagi sozlama modulidan MEYOR ni nisbiy import qiling. hisob(a) butun o‘lchovlar ro‘yxatini oladi.'
                pre="__package__ = 'stansiya.ish'\n"
                starter=pre+'\ndef hisob(a):\n    pass'
                head=pre+'from .sensor import tuzat\nfrom ..sozlama import MEYOR as limit\n\ndef hisob(a):\n'
                body='v = [tuzat(x) for x in a]\nreturn '+expr
            elif topic=='9.5':
                files=devices
                intro='hisob(obj) berilgan obyektni tekshirsin. Ochiq nom pastki chiziq bilan boshlanmaydi. Nomlar ro‘yxatida alifbo tartibidan foydalaning. Misoldagi qurilma(i) test obyektini tayyorlaydi.'
                head='from qurilmalar import qurilma\n\ndef hisob(obj):\n'
                starter=head+'    pass'
                body=('names = sorted(n for n in dir(obj) if not n.startswith("_"))\n' if 'names' in expr else '')+'return '+expr
            elif topic=='9.6':
                files=[];kind='prog';name='main'
                intro='Bir qatorda probel bilan ajratilgan butun sonlar beriladi; qator bo‘sh bo‘lishi mumkin. hisob(a) natijani qaytarsin. main() kiritishni o‘qib natijani chiqarsin. Import paytida o‘qish yoki chiqarish bo‘lmasin; main() faqat skript sifatida ishga tushganda chaqirilsin. Oxirgi test modulni import qilib hisob(a) ni bevosita tekshiradi.'
                head='def hisob(a):\n';body='return '+expr
                starter='def hisob(a):\n    pass\n\ndef main():\n    pass\n'
            else:
                files=folders;name='hisob'
                intro='hisob(papka) mavjud katalog nomini satr sifatida oladi. Misoldagi import papkalar sinov kataloglarini tayyorlaydi. Nisbiy yo‘llarda / ishlating, saralash Python satr tartibida.'
                head='import papkalar\nfrom pathlib import Path\n\ndef hisob(papka):\n'
                starter=head+'    pass'
                body='root = Path(papka)\n'+('files = [p for p in root.rglob("*") if p.is_file()]\n' if 'files' in expr else '')+mutations.get(expr,'return '+expr)
            code=head+indent(body,'    ')+'\n'
            if kind=='prog':
                code+='\ndef main():\n    a = list(map(int, input().split()))\n    print(hisob(a))\n\nif __name__ == "__main__":\n    main()\n'
            yield dict(id=f'practice30-{topic}-k{i:02}',topic=topic,kind=kind,name=name,collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro+' '+task),solution=code,starter=starter+'\n',files=files,hint=None)

def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=cases[t['id']]) for t in entries()]
