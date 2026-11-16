"""Build practice records from lesson prompts and deterministic classroom datasets."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).parent
datasets = {
'13.5': ('rows, q, n','rows — (ID, nom, narx) yozuvlari, q — qidiruv matni, n — manfiy bo‘lmagan son.', [
([], 'A', 0), ([(1,'Atlas',3)],'Atlas',1), ([(3,'Qalam',6),(1,'Qalam',2),(2,'Ali',6)],'Qalam',3), ([(5,'Matn',0),(7,'Atlas',4),(3,'Ona',2),(1,'Ali',6)],'a',2), ([(4,'Aziz',8),(6,'Aziz',8),(9,'Mirae',12)],'Az',8)]),
'13.6': ('ctx, q, items, s','ctx — satr qiymatli kontekst, q — kalit yoki band nomi, items — menyu bandlari, s — shablon.', [
({},'x',[],''),({'title':'Atlas','footer':''},'title',['title','Kitob'],'{{title}}'),({'title':'<A&B>','a':'','footer':'Mirae'},'title',['x','title','x',''],'<b>{{title}}</b>{{no}}'),({'title':'','x':'<Uzun>','unused':'U'},'x',[' x ','','x','x','<A>'],'{{x}} {{x}} {{title}}'),({'footer':'Salomlar','title':'Darslik'},'footer',['footer','A','A&B'],'{{footer}} {{missing}}')]),
'13.7': ('path, ids, n','path — mutlaq URL yo‘li, ids — mavjud musbat ID lar, n — izlanayotgan ID.', [
('/',[],1),('/post/2/',[2,4,4],2),('/post/3',[1,3,7],3),('/old/arxiv/',[4,2,1],3),('/post/099/',[1,9,9,10],9)]),
'13.8': ('items, body, method, n','items — id maydonli yozuvlar, body — JSON lug‘ati, method — HTTP usuli, n — manfiy bo‘lmagan butun son. title berilsa, u satr.', [
([],{},'GET',0),([{'id':1,'title':'Ona','x':0}],{'title':' Ona '},'get',1),([{'id':3},{'id':2,'title':'  '},{'id':5,'title':'Uy'}],{'title':' yangi ','extra':'o‘quv'},'POST',0),([{'id':2,'title':'Uy'},{'id':7,'title':'uy'}],{'id':2,'title':'UY'},'DELETE',2),([{'id':8,'title':'Bog‘'}],{'title':'  '},'put',3)]),
'13.9': ('env, deps, root','env — muhit sozlamalari lug‘ati, deps — paket nomlari yoki nom==versiya satrlari, root — loyiha katalogi. PORT berilsa, butun son yozilgan satr.', [
({},[],'/app'),({'DEBUG':'1','KEY':'','HOSTS':'*','PORT':'0'},['Django','redis'],'/srv/test/'),({'STAGE':'prod','KEY':'namuna','HOSTS':' a.uz, B.uz,a.uz ','HOST':'A.UZ','PORT':'8080','PROJECT':'mirae'},['Django==5','gunicorn==23'],'/srv/mirae'),({'STAGE':'prod','PORT':'65536','KEY':'test','HOSTS':'','STATIC_ROOT':'/static'},['Django==5','django==6','gunicorn'],'/'),({'STAGE':'qa','HOSTS':'lab.uz','PORT':'65535','PROJECT':'lab'},['redis==2','redis==2'],'/opt/lab/')])
}
bank = []
for topic,(params,context,inputs) in datasets.items():
    for i,line in enumerate((ROOT/f'{topic}.txt').read_text().splitlines(),1):
        title,prompt,expr = line.split('|')
        header = f'def hisob({params}):\n'
        solution = header+'    return '+expr+'\n'
        namespace = {}
        exec(solution,namespace)
        tests = [{'call':'hisob'+repr(args),'expect':repr(namespace['hisob'](*args))} for args in inputs]
        assert len({t['expect'] for t in tests})>1,(topic,title)
        bank.append(dict(id=f'practice30-{topic}-f{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(context+' '+prompt),solution=solution,starter=header+'    pass\n',files=[],tests=tests,hint=None))
assert len(bank)==150
(ROOT/'bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2))
