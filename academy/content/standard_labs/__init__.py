"""File, archive, database, random and messaging exercises with pinned examples."""
from html import escape
from pathlib import Path
from textwrap import indent
import json
import re

ROOT=Path(__file__).parent
TEXTS=['OK\n','', '  # Bob\n\nOK OK\nOK OK\n\ta=3\na=8\neski\n', '#\nana\n  \nÖzbek\nabc=1', 'ok\nX\tY\n# izoh\nb=b']
ARCHIVES=[[('a.txt','OK')],[],[('d/',''),('d/a.txt','eski'),('a.txt','eski'),('b.csv',''),('empty/','')],[('p/q/t.csv','1,2'),('r/data','Ö'),('p/zero.txt','')],[('x.txt','bir\niki'),('x.csv','OK'),('y.txt','')]]
SALES=[[(3,'A',5)],[],[(1,'A',0),(3,'A',6),(5,'A',-6),(6,'B',6),(8,'B',0),(9,'B',-6),(11,'B',0)],[(1,"O'quv",-3),(2,"O'quv",4),(3,'A',1),(4,'A',0)],[(2,'B',-2),(5,'B',-2),(7,'A',5),(8,'A',5)]]
MAIL=[('Dars','Ali <a@example.org>','','Salom!',[('a.txt','OK')]),('',None,'','',[]),('Re: Amal','a@example.org, Bob <b@example.net>','a@example.org, c@example.org','https://example.org/a https://example.org/a https://example.org/b',[('a.txt','eski'),('a.txt','eski'),('x.csv','')]),(None,'x@example.net','','Tugadi!\nKutish',[('d.csv','12'),('z.txt','abc')]),('Qayd',None,'c@example.net','Bajarildi!\nhttps://example.org/q',[('empty.txt','')])]
def fixture(name,source):
    return dict(name=name,code=source)
zip_fixture=fixture('arxivlar.py',f"""from zipfile import ZipFile
for i, entries in enumerate({ARCHIVES!r}):
    with ZipFile(f'z{{i}}.zip','w') as z:
        for name,text in entries:
            z.writestr(name,text.encode())
""")
db_fixture=fixture('bazalar.py',f"""import sqlite3
for i,rows in enumerate({SALES!r}):
    db=sqlite3.connect(f'b{{i}}.db')
    db.execute('CREATE TABLE savdo(id INTEGER PRIMARY KEY,bolim TEXT,summa INTEGER)')
    db.executemany('INSERT INTO savdo VALUES(?,?,?)',rows)
    db.commit()
    db.close()
""")
mail_fixture=fixture('xatlar.py',f"""from email.message import EmailMessage
def xat(i):
    mavzu,to,cc,body,files={MAIL!r}[i]
    m=EmailMessage()
    if i != 1: m['From']=('mentor@example.org' if i%2==0 else 'team@example.net')
    if mavzu is not None: m['Subject']=mavzu
    if to: m['To']=to
    if cc: m['Cc']=cc
    m.set_content(body)
    for name,data in files:
        m.add_attachment(data.encode(),maintype='application',subtype='octet-stream' if name.endswith('.txt') else 'csv',filename=name)
    return m
""")
random_bodies={
'SHUFFLE':'v = list(a)\nr.shuffle(v)\nreturn v',
'PAIRS':'v = list(a)\nr.shuffle(v)\nreturn [v[i:i+2] for i in range(0,len(v),2)]',
'HIST':'v = [r.randint(1,6) for _ in range(n)]\nreturn {x:v.count(x) for x in range(1,7)}',
'PARITY':'v = [r.randint(1,10) for _ in range(n)]\nreturn ([x for x in v if x%2==0],[x for x in v if x%2])',
'TEAMS':'v = list(a)\nr.shuffle(v)\nreturn v[::2],v[1::2]',
'WALK':'p = low = high = 0\nfor _ in range(n):\n    p += r.choice([-1,1])\n    low, high = min(low,p), max(high,p)\nreturn low,high,p',
'PEAK':'v = [r.randint(0,9) for _ in range(n)]\nreturn [i for i in range(1,len(v)-1) if v[i-1]<v[i]>v[i+1]]',
'DUP':'seen = set()\nfor i in range(n):\n    x = r.randint(1,5)\n    if x in seen: return i\n    seen.add(x)\nreturn None',
'FIXED':'v = list(range(len(a)))\nr.shuffle(v)\nreturn sum(i==x for i,x in enumerate(v))',
'RESERVE':'ids = r.sample(range(len(a)),min(n,len(a)))\nreturn [a[i] for i in ids],[x for i,x in enumerate(a) if i not in ids]',
'RETURN':'v = []\np = 0\nfor i in range(1,n+1):\n    p += r.choice([-1,1])\n    if p==0: v.append(i)\nreturn v',
'STOCK':'stock, miss = 3, 0\nfor _ in range(n):\n    demand = r.randint(0,3)\n    miss += max(0,demand-stock)\n    stock = max(0,stock-demand)\nreturn stock,miss',
'RUNS':"v = []\nfor _ in range(n):\n    x = r.choice(['A','B'])\n    if v and v[-1][0]==x: v[-1]=(x,v[-1][1]+1)\n    else: v.append((x,1))\nreturn v"}
mail_bodies={
'SEND':"if 'To' not in m: return False\nyubor(m)\nreturn True",
'LIMIT':"if 'To' not in m or sum(len(p.get_payload(decode=True)) for p in parts)>5: return False\nyubor(m)\nreturn True",
'UNIQUE':"names = [p.get_filename() for p in parts]\nif 'To' not in m or not names or len(set(names))!=len(names): return False\nyubor(m)\nreturn True",
'FIRST':"for url in m.get_body(preferencelist=('plain',)).get_content().split():\n    if url.startswith('https://'): return och(url)\nreturn None",
'LINKS':"urls = dict.fromkeys(w for w in m.get_body(preferencelist=('plain',)).get_content().split() if w.startswith('https://'))\nfor url in urls: och(url)\nreturn len(urls)",
'DRAFT':"new = EmailMessage()\nfor key in ('From','To'):\n    if key in m: new[key]=str(m[key])\nnew['Subject']='Hisobot: '+str(m.get('Subject',''))\nnew.set_content(m.get_body(preferencelist=('plain',)).get_content())\nyubor(new)\nreturn None"}
def entries():
    for path in sorted(ROOT.glob('*.txt')):
        for i,row in enumerate(path.read_text().splitlines(),1):
            title,task,expr=row.split('|');topic=path.stem
            files=[];pre='';params='f';body='';intro=''
            if topic=='10.3':
                files=[fixture(f't{j}.txt',s) for j,s in enumerate(TEXTS)]
                pre='from pathlib import Path\n';body="s = Path(f).read_text(encoding='utf-8')\n"
                if 11<=i<=20:
                    params='f, natija';intro='Manba va natija UTF-8 fayl yo‘llari. Funksiya None qaytarsin.'
                    files += [fixture(f'n{j}.txt','old|') for j in range(5)]
                else:intro='f — UTF-8 matn faylining yo‘li. Satrlar splitlines() qoidasida ajratiladi.'
                if expr=='APPEND':body+="with open(natija,'a',encoding='utf-8') as out:\n    out.write(s)"
                else:
                    if 'a' in re.findall(r'\b\w+\b',expr):body+='a = s.splitlines()\n'
                    body+=f"Path(natija).write_text({expr},encoding='utf-8')" if 11<=i<=20 else 'return '+expr
            elif topic=='10.4':
                pre='import arxivlar\nfrom zipfile import ZipFile\nfrom pathlib import Path\n';files=[zip_fixture]
                intro='f — tayyor ZIP fayl yo‘li. Har bir fayl mazmuni UTF-8. Yozuv nomlari takrorlanmaydi.'
                writing=21<=i<=26 or i==30
                if writing:params='f, natija';intro+=' natija — yangi ZIP yo‘li. Funksiya None qaytarsin; katalog yozuvlari qo‘shilmasin, satrlar manba tartibida yozilsin.'
                body="with ZipFile(f) as z:\n    names = [x.filename for x in z.infolist() if not x.is_dir()]\n"
                body+=indent(("with ZipFile(natija,'w') as out:\n    for name,data in "+expr+":\n        out.writestr(name,data)") if writing else 'return '+expr,'    ')
            elif topic=='10.7':
                pre='import bazalar\nimport sqlite3\nfrom contextlib import closing\n';params='f, q';files=[db_fixture]
                intro='f — SQLite fayli. savdo jadvalida id (yagona butun son), bolim (matn), summa (butun son) bor. q — bo‘lim nomi. Natija:'
                args=', (q,)' if '?' in expr else ''
                body='with closing(sqlite3.connect(f)) as db:\n    cur = db.execute('+repr(expr)+args+')\n'
                if 21<=i<=23:body+='    db.commit()\n    return cur.rowcount'
                elif i in (1,2,3,6,7,8,9,10,28):body+='    row = cur.fetchone()\n    return row[0] if row else None'
                elif i in (4,5,13,16,19,27):body+='    return [row[0] for row in cur]'
                else:body+='    return cur.fetchall()'
            elif topic=='10.9':
                pre='from random import Random\n';params='seed, n, a'
                intro='Alohida Random(seed) generatoridan foydalaning. n nomanfiy butun son, a nomlar ro‘yxati.'
                body='r = Random(seed)\n'+random_bodies.get(expr,'return '+expr)
                if i==30:params='n, tanla';body='return '+expr;intro='tanla — tashqaridan beriladigan tanlash funksiyasi.'
            else:
                pre='from xatlar import xat\nfrom email.message import EmailMessage\n';files=[mail_fixture];params='m'
                intro='m — EmailMessage obyekti. xat(i) sinov xatini yaratadi. Ilovalar iter_attachments() tartibida.'
                if expr in ('FIRST','LINKS'):params+=', och'
                elif expr in mail_bodies:params+=', yubor'
                body=mail_bodies.get(expr,'return '+expr)
                if 'parts' in body:body='parts = list(m.iter_attachments())\n'+body
            header=pre+'\ndef hisob('+params+'):\n'
            yield dict(id=f'practice30-{topic}-s{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro+' '+task),solution=header+indent(body,'    ')+'\n',starter=header+'    pass\n',files=files,hint=None)

def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=cases[t['id']]) for t in entries()]
