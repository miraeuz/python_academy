"""Build offline exercises for vector operations and Django's introductory lessons."""
import json
from pathlib import Path
from html import escape
from textwrap import indent
ROOT=Path(__file__).resolve().parent
vectors=[([],[],[],0),([2,0,-1,4],[1,2,0,3],[[2,0,-1,4],[0,0,0,0]],2),([3,-2,3],[0,-1],[[3,1],[-2,4],[3,0]],-1),([0],[5],[[]],1),([1,2,4,8,16,32],[1,0,1],[[1,2,4],[8,16,32]],3)]
proj='mirae'
core=['manage.py','mirae/settings.py','mirae/urls.py','mirae/__init__.py','mirae/asgi.py','mirae/wsgi.py']
book=['kitob/apps.py','kitob/views.py','kitob/models.py','kitob/templates/home.html','kitob/__init__.py','kitob/urls.py']
projects=[([],[],'kurs',8000),(core+book,['django.contrib.admin','kitob'],'kitob',8090),(book+['kurs/apps.py','kurs/templates/home.html'],['kitob','kitob.apps.KitobConfig','kitob'],'kurs',8080),(['demo/urls.py','kurs/views.py'],['django.contrib.auth'],'demo',9000),(core+['blog/apps.py','blog/views.py','blog/templates/x.html'],['blog.apps.BlogConfig'],'blog',8001)]
fixture="""class Request:
    def __init__(self, method, path, get, post):
        self.method,self.path,self.GET,self.POST=method,path,get,post

def render(request, template, context, status=200):
    return {'template':template,'context':context,'status':status}
"""
requests=[('GET','/',{}, {},[]),('GET','/kurs/Alg/',{'name':'Alg','q':' al ','page':'2','format':'json','title':'A','order':'desc'}, {},['Alg','ALFA','Mat','Alg']),('POST','/kurs/new/',{'q':' ','name':'x'},{'name':' Alg ','body':' '},['Alg','B']),('HEAD','/b/',{'page':'bad'},{},['B']),('POST','/create',{}, {'name':'  ','body':'OK'},['X']),('POST','/new',{}, {'name':'Kitob','body':'Yangi'},['A'])]
def field(t,**kw):return dict(type=t,**kw)
cf=field('CharField',max_length=5,choices=[('a','Faol'),('b','Kutish')],unique=True)
s1={'code':cf,'son':field('IntegerField',default=0),'pk':field('IntegerField',primary_key=True)}
s2={'code':field('CharField',max_length=2,choices=[('a','Faol')],null=True,blank=True),'son':field('CharField',max_length=4),'joy':field('IntegerField')}
schemas=[({}, {},{},'a',1),(s1,s2,{'code':'uzunmatn','son':2,'pk':3},'code','a'),(s2,s1,{'code':'b','son':'12345'},'code',0),({'x':field('IntegerField',primary_key=True),'y':field('IntegerField',primary_key=True)}, {},{'x':0},'x',3),({'nom':field('CharField',max_length=4,blank=True,default='')},{'nom':field('CharField',max_length=4,blank=True,default='')},{'nom':'Ali'},'nom','Ali')]
settings={'list_display':['id','name','name','missing'],'list_filter':['group'],'search_fields':['name','group'],'ordering':['-id'],'list_per_page':2,'readonly_fields':['id'],'fields':['id','name','group']}
rows=[{'id':3,'name':'Ali','group':'A'},{'id':1,'name':'Alim','group':'B'},{'id':2,'name':'Bek','group':'A'}]
admins=[({},[],'Kitob','x',1),({'Kurs':settings,'Kitob':{}},rows,'Kurs','al',1),({'Kurs':settings},rows,'Kurs','A',2),({'Kurs':{'list_display':['id'],'ordering':['name','id'],'search_fields':['name'],'list_per_page':1}},rows,'Kurs','name',1),({'Kitob':{}},[{'id':4}],'X','',0)]
bank=[]
for path in sorted(ROOT.glob('*.txt')):
 for i,r in enumerate(path.read_text().splitlines(),1):
    title,prompt,expr=r.split('|');topic=path.stem;setup='';pre='';files=[];ns={}
    if topic=='12.10':
        params='a, b, m, k';intro='Darsdagi kabi NumPy amallarini sof Python ro‘yxatlari bilan ifodalang. a va b sonli vektorlar, m to‘g‘ri to‘rtburchak matritsa, k butun son. ';calls=['hisob'+repr(x) for x in vectors]
    elif topic=='13.1':
        params='files, apps, p, q, n';intro='files — loyiha fayllarining takrorsiz nisbiy yo‘llari, apps — INSTALLED_APPS, p — loyiha paket nomi, q — so‘ralgan nom, n — port. ';calls=['hisob'+repr((f,a,('demo' if n==9000 else proj),q,n)) for f,a,q,n in projects]
    elif topic=='13.2':
        params='r, kurs';intro='r — dars uchun Request obyekti, GET va POST maydonlari satr qiymatli lug‘atlar. kurs — kurs nomlari ro‘yxati. Berilgan render yordamchisi shablon, kontekst va statusni qaytaradi. ';pre='from dars_http import Request, render\n';files=[dict(name='dars_http.py',code=fixture)];exec(fixture,ns)
        calls=['hisob(Request'+repr(tuple(v[:4]))+','+repr(v[4])+')' for v in requests]
    elif topic=='13.3':
        params='d, e, row, q, x, app';intro='d va e — eski va yangi model sxemalari (nom:maydon tavsifi), row — yozuv, q — tanlangan maydon, x — sinov qiymati, app — ilova nomi. ';calls=['hisob'+repr(tuple(v)+(app,)) for v,app in zip(schemas,['a','kurs','kitob','test','blog'])]
    else:
        params='reg, rows, q, term, page';intro='reg — model nomidan ModelAdmin sozlamalariga lug‘at, rows — q modeliga berilgan sinov yozuvlari (id mavjud), term — qidiruv matni, page — sahifa raqami. Noma’lum model sozlamalari bo‘sh deb olinsin. ';setup='cfg=reg.get(q,{})';calls=['hisob'+repr(v) for v in admins]
    h=pre+'\ndef hisob('+params+'):\n';b=expr.replace('~','\n') if '~' in expr or expr.startswith('return ') else 'return '+expr
    solution=h+indent((setup+'\n' if setup else '')+b,'    ')+'\n'
    exec(solution.replace(pre,'',1) if pre else solution,ns)
    tests=[dict(call=c,expect=repr(eval(c,ns))) for c in calls]
    bank.append(dict(id=f'practice30-{topic}-f{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro+prompt),solution=solution,starter=h+'    pass\n',files=files,tests=tests,hint=None))
(ROOT/'bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2))
for t in bank:
 if len({x['expect'] for x in t['tests']})==1: print(t['id'])
