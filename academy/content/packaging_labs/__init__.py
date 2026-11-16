"""Offline packaging and environment exercises."""
from pathlib import Path
from html import escape
from textwrap import indent
import json
ROOT=Path(__file__).parent
intro={
'11.1':'d — o‘rnatilgan nom:versiya lug‘ati, c — paket nomidan katalog versiyalari ro‘yxatiga lug‘at, q — so‘ralgan nom. Versiyalar uchta nomanfiy butun sondan iborat. ',
'11.2':'env — muhit nomidan uning paket:versiya lug‘atiga xarita. q — muhit nomi, nom — paket nomi. prefix va base — sys.prefix va sys.base_prefix qiymatlari. ',
'11.3':'Fayllarda odatiy Pipfile (TOML) va Pipfile.lock (JSON) bor. f va lock — ularning yo‘llari, q — paket nomi. Talablar satr, lock version qiymatlari == bilan boshlanadi. Yo‘q bo‘limni bo‘sh deb oling. ',
'11.4':'s — requirements.txt matni. Satrlarda izoh, bo‘sh joy, oddiy nom, nom==versiya yoki nom>=versiya bo‘ladi. Izoh alohida satrda keladi. g — paketdan bevosita bog‘liqliklar ro‘yxatiga graf, q — paket, v — uch qismli sonli versiya. ',
'11.5':'f — pyproject.toml yo‘li, files — loyihadagi nisbiy fayl yo‘llari ro‘yxati, q — so‘rov nomi. Yo‘q bo‘lim yoki ro‘yxatni bo‘sh deb oling. '}
def toml(d):
    def value(v):
        if isinstance(v,dict):return '{'+', '.join(json.dumps(k)+' = '+value(x) for k,x in v.items())+'}'
        if isinstance(v,list):return '['+', '.join(map(value,v))+']'
        return json.dumps(v,ensure_ascii=False)
    return '\n'.join('['+k+']\n'+'\n'.join(json.dumps(n)+' = '+value(v) for n,v in vals.items()) for k,vals in d.items())
def load():
    bank=json.loads((ROOT/'bank.json').read_text())
    return bank
