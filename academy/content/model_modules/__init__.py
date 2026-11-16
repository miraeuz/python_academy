"""Gradeable workbooks on Python models and modules."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent

def entries():
    for p in sorted(ROOT.glob('*.txt')):
        for i,row in enumerate(p.read_text().splitlines(),1):
            title,task,expr=row.split('|')
            files=[]
            topic=p.stem
            if topic=='8.11':
                desc='Yozuv dataclassini yarating: nom (str), son (int, standart 1). hisob(a) funksiyasiga Yozuv obyektlari ro‘yxati beriladi.'
                head='from dataclasses import dataclass\n\n@dataclass\nclass Yozuv:\n    nom: str\n    son: int = 1\n\ndef hisob(a):\n'
                starter='from dataclasses import dataclass\n\n@dataclass\nclass Yozuv:\n    pass\n\ndef hisob(a):\n    pass'
                setup=''
            elif topic=='8.12':
                desc='Panel ichida Holat Enum sinfini yarating: KUT=0, ISH=1, STOP=2. hisob(a) shu Enum a’zolari ro‘yxatini qabul qiladi.'
                head='from enum import Enum\n\nclass Panel:\n    class Holat(Enum):\n        KUT = 0\n        ISH = 1\n        STOP = 2\n\ndef hisob(a):\n'
                starter='from enum import Enum\n\nclass Panel:\n    pass\n\ndef hisob(a):\n    pass'
                setup='H = Panel.Holat'
            elif topic=='8.13':
                if i%3==1:
                    desc='FormatMixin.hisob() ni yozing. Model undan meros olsin. Model(s) obyektida matn atributi saqlanadi.'
                    head='class FormatMixin:\n    def hisob(self):\n'
                    setup='s = self.matn'
                    end='\nclass Model(FormatMixin):\n    def __init__(self, s):\n        self.matn = s\n'
                    starter=head+'        pass\n'+end
                elif i%3==2:
                    desc='Model(s) obyektida faqat matn atributiga ruxsat berish uchun __slots__ ishlating. hisob() metodini yozing.'
                    head='class Model:\n    __slots__ = ("matn",)\n\n    def __init__(self, s):\n        self.matn = s\n\n    def hisob(self):\n'
                    starter=head.replace('    __slots__ = ("matn",)\n','')+'        pass'
                    setup='s = self.matn';end=''
                else:
                    desc='bezat sinf dekoratori sinfga hisob(self) metodini biriktirsin va sinfni qaytarsin. Model(s) obyektida matn atributi bor.'
                    head='def bezat(cls):\n    def hisob(self):\n';setup='s = self.matn'
                    end='    cls.hisob = hisob\n    return cls\n\n@bezat\nclass Model:\n    def __init__(self, s):\n        self.matn = s\n'
                    starter='def bezat(cls):\n    pass\n\n'+end.split('@bezat')[1].lstrip()
            elif topic=='9.1':
                desc='Ilova bergan mirae_tarif.py modulidagi narx(son) funksiyasini import qiling. hisob(a) ga nomanfiy buyurtma miqdorlari beriladi. Har miqdor uchun shu modul narxini ishlating.'
                files=[dict(name='mirae_tarif.py',code='def narx(son):\n    return 3 * min(son, 5) + 2 * max(0, son - 5)\n')]
                head='from mirae_tarif import narx\n\ndef hisob(a):\n';setup='v = [narx(x) for x in a]';starter='def hisob(a):\n    pass'
            else:
                desc='Oddiy .py modullari qidiruvini modellashtiring. hisob(nom, yol, disk, kesh): yol — tartibli papkalar ro‘yxati, disk — papkadan fayl nomlari ro‘yxatiga lug‘at, kesh — oldin yuklangan nomlardan qiymatlarga lug‘at. Kiritilgan ma’lumotlar o‘zgarmasin.'
                head='def hisob(nom, yol, disk, kesh):\n';starter=head+'    pass';setup='hit = [p for p in yol if nom + ".py" in disk.get(p, [])]'
            depth='        ' if topic=='8.13' else '    '
            code=head+(depth+setup+'\n' if setup else '')+depth+'return '+expr+'\n'+(end if topic=='8.13' else '')
            if topic=='8.13' and i%3==0:starter=starter.replace('class Model:', '@bezat\nclass Model:')
            yield dict(id=f'practice30-{topic}-m{i:02}',topic=topic,kind='func',name='Model' if topic=='8.13' else 'hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(desc+' '+task),solution=code,starter=starter+'\n',files=files,hint=None)

def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=cases[t['id']]) for t in entries()]
