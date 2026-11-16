from pathlib import Path
from html import escape
from textwrap import indent
import json,csv,io,re
from urllib.parse import urljoin,urlsplit
from fixtures import Page,Sahifa,Reader,Writer
ROOT=Path(__file__).resolve().parent
htmls=['', '<html lang="uz"><h1>A</h1><p>Bir</p><a href="/a"> A </a></html>', '<meta name="description" content="Dars"><h2 id="x">Bob</h2><p class="card">Ali <b>OK</b></p><h4 id="x">Ichki</h4><a href="#lost"> top </a><a href="#x">X</a><img src="x.png"><h2>B</h2><p>Ikki</p>', '<table><tr><th>A</th><th>B</th></tr><tr><td>3</td><td>5</td></tr></table><a href="/b" hreflang="uz">B</a><a href="/b">Beta</a>', '<a data-k="1">Yo‘l</a><img alt="Olma" src="a"><p class="card red">OK ok</p>']
pages=[[],['# Dars\nMirae'],['# Dars\nAli OK','  ','','Ali',' ali  ','# Dars\nAli OK'],['Ali','OK','OK','x'],['x\nAli','Ali','y']]
sheets=[[],[['Ism','Ball'],['Ali',5]],[['Ism','Ball','Ball'],['Ali',5],['Ali',7],['Bek',7],['Ali',5],[],[None,'=A1']],[[None,None],['X, Y','"x"'],[True,0],['',None]],[['A']+list(range(27)),['AA1',2],['B',-1]]]
states=[{}, {'a':5},{'a':3,'b':0,'zaxira':2},{'b':-1,'x':4},{'a':0,'ab':6}]
moves=[[],[('a',-2)],[('a',-4),('b',3),('a',2)],[('z',-2),('x',1)],[('a',1),('a',-1)]]
browserdata="""def sinov(i,fun):
    def row(s,visible=True,**attrs): return (s,visible,attrs)
    full={'h1':[row('Dars')],'.card':[row(' A '),row('A',False),row('B')],'.price':[row('3'),row(' 5 '),row('x')],'a':[row('A',href='/a'),row('B',False,href='/b'),row('A2',href='/a')],'.ready':[row('ok')],'.results':[row('done')],'#go':[row('go')],'#start':[row('start')],'#search':[row('')], '#more':[row('+')], '.error':[row('x',False)]}
    data=[{},full,{**full,'.ready':[],'.error':[row('!')],'.results':[]},{'.ready':[row('ok')],'.card':[row(' X '),row('X')],'.price':[row('0')],'a':[row('x')],'.results':[row('',False)]},{'#search':[row('',False)],'#go':[row('go')],'.card':[row('A',False)]}][i]
    page=Page(data,[row('Y')] if i==1 else [],i)
    return fun(page,'/kurs/'+str(i),['','A','B','X',' '][i],[-1,1,5,0,2][i]),page.log
"""
fixture=(ROOT/'fixtures.py').read_text()
addr="""def col(n):
    if n<=0: return None
    name=''
    while n:
        n,r=divmod(n-1,26)
        name=chr(65+r)+name
    return name

def address(q):
    m=re.fullmatch(r'([A-Z]+)([1-9][0-9]*)',q)
    if not m: return None
    c=0
    for x in m[1]: c=c*26+ord(x)-64
    return int(m[2]),c
"""
select="""def selected(spec,size):
    out=[]
    for token in spec.split(','):
        p=token.strip().split('-')
        if len(p)>2 or not all(x.isascii() and x.isdecimal() for x in p): continue
        first,last=int(p[0]),int(p[-1])
        if first<1: continue
        for n in range(first,min(last,size)+1):
            if n-1 not in out: out.append(n-1)
    return out
"""
bank=[]
for path in sorted(ROOT.glob('*.txt')):
 for i,row in enumerate(path.read_text().splitlines(),1):
    title,prompt,*cols=row.split('|');topic=path.stem;expr=cols[-1];pre='';setup='';files=[];ns={};args=[]
    if topic=='12.5':
        params='html, base, q';intro='html — saqlangan sahifa. Berilgan Sahifa(html).records da har yozuv (teg, atributlar lug‘ati, ichki matn, ota indekslari) ochilish tartibida. base — asos URL, q — so‘rov. ';pre='from namuna import Sahifa\nfrom urllib.parse import urljoin, urlsplit\n';files=[dict(name='namuna.py',code=fixture.split('class Locator')[0])];setup="doc=Sahifa(html)\nels=[(t,d,s) for t,d,s,_ in doc.records]\ntags=[(t,d) for t,d,s in els]\nheadings=('h1','h2','h3','h4','h5','h6')";args=['hisob'+repr((s,'https://mirae.example/kurs/',q)) for s,q in zip(htmls,['x','A','card','uz','ok'])]
    elif topic=='12.6':
        params='page, url, q, n';pre='from namuna import sinov\n';files=[dict(name='namuna.py',code=fixture+browserdata)];intro='page — Playwright uslubidagi oflayn sinov sahifasi. url — dars manzili, q — matn, n — indeks yoki chegara. Tekshiruvchi amallar tartibini ham tekshiradi. ';args=[f'sinov({j},hisob)' for j in range(5)]
    elif topic=='12.7':
        params='reader, writer, n, q, spec';pre='from namuna import Reader, Writer\n';files=[dict(name='namuna.py',code=fixture[fixture.index('class PDFPage'):])];intro='Reader va Writer darsdagi PDF interfeysini modellashtiradi. reader.pages dagi sahifa matnini extract_text() bilan oling. Sahifa raqami 1 dan boshlanadi. ';setup="a=[p.extract_text() or '' for p in reader.pages]"
        if 'selected(' in expr:pre+=select
        if len(cols)==2:
            intro+='writer.add_page asl sahifa obyektini oladi; funksiya None qaytarsin. ';expr='for i in ('+expr+'):~    writer.add_page(reader.pages[i])'
        for j,a in enumerate(pages):
            args.append("(lambda w:(hisob(Reader("+repr(a)+"),w,"+','.join(map(repr,([0,1,3,2,-1][j],['q','Dars','Ali','OK','Ali'][j],['','1','3,1-5,0,2','2-3,7,x','3-1,2'][j])))+"),w.ids))(Writer())")
    elif topic=='12.8':
        params='a, q, n';intro='a — Excel varag‘idan o‘qilgan qatorlar ro‘yxati. Har qator katak qiymatlaridan iborat; q matn, n butun son. ';pre='import csv, io, re\n'
        if 'col(' in expr or 'address(' in expr:setup=addr
        args=['hisob'+repr((a,['bad','A1','Ball','B3','AA1'][j],[-1,1,2,26,27][j])) for j,a in enumerate(sheets)]
    else:
        params='d, q, n, a';intro='d — omborning nom:butun son lug‘ati, q — nom, n — son, a — (nom,farq) harakatlari. So‘rov d ni o‘zgartirmaydi. Buyruq d ni joyida yangilab None qaytaradi. '
        if prompt.startswith('Buyruq') and '~' not in expr:expr+='~return None'
        for j,d in enumerate(states):args.append('(lambda d:(hisob(d,'+','.join(map(repr,(['x','a','a','q','a'][j],[0,2,1,3,-1][j],moves[j])))+'),d))('+repr(d)+')')
    h=pre+'\ndef hisob('+params+'):\n';b=expr.replace('~','\n') if '~' in expr or expr.startswith('return ') else 'return '+expr
    solution=h+indent((setup+'\n' if setup else '')+b,'    ')+'\n'
    import types,sys
    if files:
        module=types.ModuleType('namuna');exec(files[0]['code'],module.__dict__);sys.modules['namuna']=module
    exec(solution,ns);tests=[dict(call=c,expect=repr(eval(c,ns))) for c in args]
    bank.append(dict(id=f'practice30-{topic}-w{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro+prompt),solution=solution,starter=h+'    pass\n',files=files,tests=tests,hint=None))
(ROOT/'bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2))
for t in bank:
 if len({c['expect'] for c in t['tests']})==1: print(t['id'])
