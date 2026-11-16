"""Topic-specific class contracts and pinned judge cases for lessons 8.6–8.10."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
contracts = {
    '8.6': ('Model Asos sinfidan meros olsin. Asos konstruktoriga nomanfiy butun son beriladi. Model.hisob() metodi asosdagi qiymat() natijasini quyidagicha qayta ishlasin.',
            'class Asos:\n    def __init__(self, n):\n        self.n = n\n\n    def qiymat(self):\n        return self.n\n\nclass Model(Asos):\n    def hisob(self):\n', 'n = super().qiymat()'),
    '8.7': ('Hisobot abstrakt sinfining hisob(a) metodini Model sinfida amalga oshiring. a — butun sonlar ro‘yxati.',
            'from abc import ABC, abstractmethod\n\nclass Hisobot(ABC):\n    @abstractmethod\n    def hisob(self, a):\n        pass\n\nclass Model(Hisobot):\n    def hisob(self, a):\n', ''),
    '8.8': ('yig(manbalar) funksiyasini yozing. Har bir manba matn() metodiga ega va satr qaytaradi. Turiga bog‘lanmasdan har manbadan aynan bir marta o‘qing.',
            'def yig(manbalar):\n', 'a = [manba.matn() for manba in manbalar]'),
    '8.9': ('Model(n) obyektida qiymat nomli o‘qiladigan va yoziladigan property yarating. Boshlang‘ich n va har keyingi tayinlashga bir xil qoida qo‘llansin. Kirish butun son.',
            'class Model:\n    def __init__(self, n):\n        self.qiymat = n\n\n    @property\n    def qiymat(self):\n        return self._qiymat\n\n    @qiymat.setter\n    def qiymat(self, n):\n', ''),
    '8.10': ('list turidan meros oladigan Model yarating. hisob() joriy butun sonlar ro‘yxati uchun natijani qaytarsin va ro‘yxatni o‘zgartirmasin.',
             'class Model(list):\n    def hisob(self):\n', 'a = self'),
}

def entries():
    for topic, (intro, header, setup) in contracts.items():
        depth = '    ' if topic == '8.8' else '        '
        for i, row in enumerate((ROOT / (topic+'.txt')).read_text().splitlines(), 1):
            title, prompt, expr = row.split('|')
            lines = ([setup] if setup else []) + [('self._qiymat = ' if topic=='8.9' else 'return ')+expr]
            yield dict(id=f'practice30-{topic}-p{i:02}', topic=topic, kind='func', collection='practice30',
                       name='yig' if topic=='8.8' else 'Model', lv=1+(i-1)//10, title=title,
                       prompt=escape(intro+' '+prompt), solution=header+''.join(depth+s+'\n' for s in lines),
                       starter=header+depth+'pass\n', files=[], hint=None)

def load():
    cases = json.loads((ROOT/'cases.json').read_text())
    return [dict(task, tests=cases[task['id']]) for task in entries()]
