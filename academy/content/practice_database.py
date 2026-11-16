"""14.12. SQLite workbooks use independent, inspectable in-memory databases."""
from html import escape

TASKS = []
HELPER = '''import sqlite3

def yarat(n):
    db = sqlite3.connect(":memory:")
    db.execute("create table tovar(id integer primary key, nom text, guruh text, narx integer, son integer)")
    db.execute("create table sotuv(id integer primary key, tid integer, kun text, dona integer)")
    katalog = [
        [(1,"Non","Oziq",4,5),(2,"Sut","Oziq",8,0),(3,"Qalam","Ofis",4,2)],
        [],
        [(9,"O'rik","Meva",6,0)],
        [(4,"A","X",2,3),(6,"B","Y",5,3),(8,"C","X",5,1)]
    ]
    savdo = [
        [(1,1,"2026-01-01",2),(2,1,"2026-01-02",1),(3,3,"2026-01-02",3)],
        [],
        [(1,9,"2026-02-01",1)],
        [(1,6,"2026-01-01",2),(2,8,"2026-01-01",1),(3,6,"2026-02-01",2)]
    ]
    db.executemany("insert into tovar values(?,?,?,?,?)", katalog[n-1])
    db.executemany("insert into sotuv values(?,?,?,?)", savdo[n-1])
    db.commit()
    return db
'''
SCHEMA = 'tovar(id, nom, guruh, narx, son) — katalog; sotuv(id, tid, kun, dona) — savdo. tid mahsulot id siga mos. kun ISO sana. '
def add(title,prompt,query,answers, *, args=None, names='', update=None):
    num=len(TASKS)+1
    sig='def yechim(db'+(', '+names if names else '')+'):'
    calls=[]
    for i,expected in enumerate(answers,1):
        params=args[i-1] if args else ()
        call='yechim(yarat('+str(i)+')'+''.join(', '+repr(x) for x in params)+')'
        if update:
            call='(lambda db: (yechim(db'+''.join(', '+repr(x) for x in params)+'), db.execute('+repr(update)+').fetchall())[1])(yarat('+str(i)+'))'
        calls.append(dict(call=call,expect=repr(expected)))
    starter='from baza import yarat\n\n'+sig+'\n    pass\n'
    solution=starter.replace('    pass','\n'.join('    '+line for line in query.splitlines()))
    TASKS.append(dict(id=f'practice30-14.12-i{num:02}',topic='14.12',kind='func',name='yechim',
        lv=1+(num-1)//10,collection='practice30',title=title,prompt=escape(SCHEMA+prompt),
        starter=starter,solution=solution,tests=calls,files=[dict(name='baza.py',code=HELPER)],hint=None))
def sql(title,prompt,statement,answers,*,scalar=False,**kw):
    params=', ('+kw['names']+',)' if kw.get('names') else ''
    expr='db.execute('+repr(statement)+params+')'
    add(title,prompt+(' Bitta qiymat qaytaring.' if scalar else ' Natija kortejlar roʻyxati boʻlsin.'),
        'return '+expr+('.fetchone()[0]' if scalar else '.fetchall()'),answers,**kw)

sql('Katalog hajmi','Katalogdagi mahsulotlar sonini aniqlang.','select count(*) from tovar',[3,0,1,3],scalar=True)
sql('Tokchadagi oxirgi dona','Qoldigʻi nol mahsulot nomlarini id boʻyicha oʻsish tartibida bering.','select nom from tovar where son=0 order by id',[[('Sut',)],[],[("O'rik",)],[]])
sql('Narxlar chegarasi','Eng arzon va eng qimmat narxni bitta qatorda bering. Boʻsh jadvalda ikkala qiymat None.','select min(narx), max(narx) from tovar',[[(4,8)],[(None,None)],[(6,6)],[(2,5)]])
sql('Katalog boʻlimlari','Turli guruh nomlarini alifbo tartibida bering.','select distinct guruh from tovar order by guruh',[[('Ofis',),('Oziq',)],[],[('Meva',)],[('X',),('Y',)]])
sql('Peshtaxta narxlari','Nom va narxni narx kamayishi, tenglikda id oʻsishi boʻyicha yozing.','select nom,narx from tovar order by narx desc,id',[[('Sut',8),('Non',4),('Qalam',4)],[],[("O'rik",6)],[('B',5),('C',5),('A',2)]])
sql('Katalogdan aniq nom','ism parametriga aynan mos mahsulotlar id larini oʻsish tartibida toping. Parametrni ? orqali uzating.','select id from tovar where nom=? order by id',[[(1,)],[],[(9,)],[]],args=[('Non',),('',),("O'rik",),('a',)],names='ism')
sql('Ombordagi jami dona','Qoldiqlar yigʻindisini toping. Boʻsh jadval uchun 0.','select coalesce(sum(son),0) from tovar',[7,0,0,7],scalar=True)
sql('Savdo sanalari','Savdo amalga oshirilgan turli sanalarni yangisidan eskisiga yozing.','select distinct kun from sotuv order by kun desc',[[('2026-01-02',),('2026-01-01',)],[],[('2026-02-01',)],[('2026-02-01',),('2026-01-01',)]])
sql('Arzon mahsulotlar chegarasi','Narxi chegara dan oshmaydigan mahsulotlar sonini aniqlang.','select count(*) from tovar where narx<=?',[2,0,0,3],scalar=True,names='chegara',args=[(4,),(0,),(5,),(5,)])
sql('Birinchi chek','Eng kichik savdo id siga mos sana va donani bitta qatorda bering. Savdo boʻlmasa boʻsh roʻyxat.','select kun,dona from sotuv order by id limit 1',[[('2026-01-01',2)],[],[('2026-02-01',1)],[('2026-01-01',2)]])
sql('Tokcha qiymati','Har mahsulot uchun nom va narx × qoldiqni toping. Faqat qoldiqli mahsulotlar, id tartibida.','select nom,narx*son from tovar where son>0 order by id',[[('Non',20),('Qalam',8)],[],[],[('A',6),('B',15),('C',5)]])
sql('Guruhlar inventari','Har guruh uchun [guruh, mahsulot turlari soni, jami qoldiq] ustunlarini guruh tartibida bering.','select guruh,count(*),sum(son) from tovar group by guruh order by guruh',[[('Ofis',1,2),('Oziq',2,5)],[],[('Meva',1,0)],[('X',2,4),('Y',1,3)]])
sql('Koʻp harakatli mahsulot','Kamida ikki savdo yozuvi bor mahsulotlar uchun tid va yozuvlar sonini tid tartibida bering.','select tid,count(*) from sotuv group by tid having count(*)>=2 order by tid',[[(1,2)],[],[],[(6,2)]])
sql('Chekda mahsulot nomi','Savdo id tartibida mahsulot nomi va sotilgan donani yozing.','select t.nom,s.dona from sotuv s join tovar t on t.id=s.tid order by s.id',[[('Non',2),('Non',1),('Qalam',3)],[],[("O'rik",1)],[('B',2),('C',1),('B',2)]])
sql('Sanalar oraligʻidagi savdo','a va b sanalar orasida ikkala chegarani qoʻshib jami sotilgan donani toping. Savdo boʻlmasa 0.','select coalesce(sum(dona),0) from sotuv where kun between ? and ?',[4,0,0,5],scalar=True,names='a, b',args=[('2026-01-02','2026-01-02'),('2026-01-01','2026-12-31'),('2026-02-02','2026-03-01'),('2026-01-01','2026-02-01')])
sql('Hali sotilmagan tovar','Biror savdosi boʻlmagan mahsulot nomlarini id tartibida yozing.','select nom from tovar where id not in (select tid from sotuv) order by id',[[('Sut',)],[],[],[('A',)]])
sql('Kunlik tushum reyestri','Har savdo kuni uchun sana va jami tushumni sana tartibida qaytaring. Tushum dona × katalog narxi.','select kun,sum(dona*narx) from sotuv join tovar on tovar.id=tid group by kun order by kun',[[('2026-01-01',8),('2026-01-02',16)],[],[('2026-02-01',6)],[('2026-01-01',15),('2026-02-01',10)]])
sql('Ikkinchi narx pogʻonasi','Katalogdagi ikkinchi eng yuqori turli narxni toping. U mavjud boʻlmasa None.','select max(narx) from tovar where narx<(select max(narx) from tovar)',[4,None,None,2],scalar=True)
sql('Qoldiqni toʻldirish rejasi','Qoldigʻi maqsad dan kam mahsulotlar uchun [id,yetishmayotgan dona]ni id tartibida bering.','select id,?1-son from tovar where son<?1 order by id',[[(2,3),(3,1)],[],[(9,1)],[(8,2)]],names='maqsad',args=[(3,),(9,),(1,),(3,)])
sql('Oʻrtachadan qimmatlar','Katalog oʻrtacha narxidan qatʼiy qimmat mahsulotlarning nomlarini id tartibida bering.','select nom from tovar where narx>(select avg(narx) from tovar) order by id',[[('Sut',)],[],[],[('B',),('C',)]])
sql('Guruhdagi narx yetakchilari','Har guruhdagi eng qimmat barcha mahsulotlarni [guruh,nom] shaklida guruh va id tartibida bering.','select guruh,nom from tovar t where narx=(select max(narx) from tovar where guruh=t.guruh) order by guruh,id',[[('Ofis','Qalam'),('Oziq','Sut')],[],[('Meva',"O'rik")],[('X','C'),('Y','B')]])
sql('Savdosi teng yetakchilar','Jami sotilgan donasi eng katta barcha mahsulotlar uchun tid va jami donani tid tartibida yozing. Faqat sotilgan mahsulotlar qatnashadi.','with j as (select tid,sum(dona) n from sotuv group by tid) select tid,n from j where n=(select max(n) from j) order by tid',[[(1,3),(3,3)],[],[(9,1)],[(6,4)]])
sql('Katalog va chiqim balansi','Har mahsulot uchun [id,joriy qoldiq,jami sotilgan dona]ni id tartibida qaytaring. Savdosiz mahsulot ham chiqsin.','select t.id,son,coalesce(sum(dona),0) from tovar t left join sotuv s on s.tid=t.id group by t.id order by t.id',[[(1,5,3),(2,0,0),(3,2,3)],[],[(9,0,1)],[(4,3,0),(6,3,4),(8,1,1)]])
sql('Oy kesimidagi tushum','Har yil-oy uchun YYYY-MM, turli savdo kunlari soni va tushumni oy tartibida bering.','select substr(kun,1,7),count(distinct kun),sum(narx*dona) from sotuv join tovar on tovar.id=tid group by substr(kun,1,7) order by 1',[[('2026-01',2,24)],[],[('2026-02',1,6)],[('2026-01',1,15),('2026-02',1,10)]])
sql('Bir kunda birga sotilganlar','Bir sanada sotilgan turli mahsulotlardan id juftlarini kichik id birinchi boʻladigan qilib toping. Har juft bir marta, ikkala id oʻsishi tartibida chiqsin.','select distinct a.tid,b.tid from sotuv a join sotuv b on a.kun=b.kun and a.tid<b.tid order by 1,2',[[(1,3)],[],[],[(6,8)]])
sql('Qoldiqdan yuqori talab','Jami sotilgan dona joriy qoldiqdan yuqori boʻlgan mahsulotlar uchun [id,farq] yozing. Farq kamayishi, tenglikda id oʻsishi boʻyicha saralang.','select t.id,sum(dona)-son from tovar t join sotuv s on t.id=s.tid group by t.id having sum(dona)>son order by 2 desc,1',[[(3,1)],[],[(9,1)],[(6,1)]])
sql('Birinchi va oxirgi tashrif','Kamida ikki turli sanada sotilgan mahsulot uchun id, birinchi va oxirgi savdo sanasini id tartibida toping.','select tid,min(kun),max(kun) from sotuv group by tid having min(kun)<max(kun) order by tid',[[(1,'2026-01-01','2026-01-02')],[],[],[(6,'2026-01-01','2026-02-01')]])
audit='select id,son from tovar order by id'
add('Shartli ombor chiqimi','Berilgan kod id li mahsulotdan n dona ayiring. n musbat va yetarli qoldiq mavjud boʻlsin. Boshqa holatda jadval oʻzgarmasin. Test bazadagi natijani oʻqiydi.',
    'with db:\n    db.execute("update tovar set son=son-? where id=? and ?>0 and son>=?", (n,kod,n,n))',
    [[(1,2),(2,0),(3,2)],[],[(9,0)],[(4,3),(6,3),(8,1)]],names='kod, n',args=[(1,3),(5,1),(9,1),(4,-1)],update=audit)
add('Sotilmagan boʻsh kartalarni yopish','Faqat qoldigʻi nol va savdo tarixi yoʻq kartalarni katalogdan oʻchiring. Test saqlanib qolgan id larni oʻqiydi.',
    'with db:\n    db.execute("delete from tovar where son=0 and id not in (select tid from sotuv)")',
    [[(1,),(3,)],[],[(9,)],[(4,),(6,),(8,)]],update='select id from tovar order by id')
add('Ikki qoldiqni birga yangilash','a kartadan b kartaga n dona oʻtkazing. Ikkala id mavjud, har xil, n musbat va a qoldigʻi yetarli boʻlsin. Bitta tranzaksiyada ikkala qoldiqni yangilang. Shart bajarilmasa hech biri oʻzgarmasin.',
    'if a == b or n <= 0:\n    return\nwith db:\n    if not db.execute("select 1 from tovar where id=?", (b,)).fetchone():\n        return\n    changed = db.execute("update tovar set son=son-? where id=? and son>=?", (n,a,n))\n    if changed.rowcount:\n        db.execute("update tovar set son=son+? where id=?", (n,b))',
    [[(1,3),(2,2),(3,2)],[],[(9,0)],[(4,3),(6,3),(8,1)]],names='a, b, n',args=[(1,2,2),(1,2,1),(9,9,1),(4,99,2)],update=audit)
