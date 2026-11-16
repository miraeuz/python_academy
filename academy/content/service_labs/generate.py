"""Build the five offline exercise sets from their prompts and fixtures."""
from html import escape
from pathlib import Path
from textwrap import indent
import json
ROOT=Path(__file__).resolve().parent
docs=[None,'Salom q.','Test q\n\nArgs:\n:param q: qiymat\n:return: natija\nExamples:\n>>> ikki(3)\n6\n>>> ikki(2)\n5','Hisob\nReturns:\n:raises ValueError: qiymat\n>>> for k in [1]:\n...     print(k)\n1\n>>> x = 4','Q uzun hujjat misoli uchun yigirma belgidan oshadigan sarlavha\nExamples:\n>>> ikki(0)\n0']
docfile={'name':'hujjatlar.py','code':f"""def tanla(i):
    def ikki(x):
        return x*2
    ikki.__doc__={docs!r}[i]
    ikki.__name__=['nol','salom','ikki','davr','ikki'][i]
    ikki.__module__=['ombor','dars','misol','sinf','mirae'][i]
    return ikki
"""}
def http(m,p,c,b=None,h=None):return dict(method=m,path=p,status=c,body=b,headers=h or {})
A='/kitob';B='/dars'
httpdata=[[],[http('GET',A,200,'Ö',{'Content-Type':'Text/Plain; charset=utf-8'})],[http('GET',A,404),http('GET',B,503),http('GET',A,200,'bor'),http('POST',B,201,'OK'),http('DELETE',B,204)],[http('GET',B,301,h={'Location':A}),http('GET',A,429,h={'Retry-After':'12'}),http('GET',A,429,h={'Retry-After':'later'})],[http('PUT',B,500),http('POST',A,400,'x'),http('GET',B,200,'q')]]
def biz(k,n,r,v,dist,city,cats,price=None):
    b=dict(id=k,name=n,rating=r,review_count=v,distance=dist,location={'city':city} if city else {},categories=[{'title':c} for c in cats])
    if price:b['price']=price
    return b
x=biz('x','Anor',4.5,20,1000,'Toshkent',['Cafe','Uzbek'],'$$')
y=biz('y','Bog‘',4,10,300,'Farg‘ona',['Cafe'],'$')
z=biz('z','Choy',3,0,200,None,[])
bizdata=[[],[x],[x,y,dict(x,rating=3),z],[z,dict(y,distance=1000),x],[dict(y,rating=5),y]]
envdata=[({},[],''),({'API_KEY':'demo-A'},['API_KEY'],'API_KEY=old'),({'API_KEY':'abc123','DB_TOKEN':'abc'},['API_KEY','DB_TOKEN','API_USER','MISSING','API_KEY'],'# izoh\nAPI_KEY=old\nAPI_KEY=new\nAPI_USER=\nBAD\n =none'),({'K':''},['K','X'],' K = yes\nK=\nX=a=b'),({'A':' ','EXTRA_KEY':'z'},['A','B'],'A=ok\nB=v\nC=one')]
def sms(sid,to,body,status):return dict(sid=sid,to=to,body=body,status=status)
n='+998901234567';m='+12025550100'
smsdata=[[],[sms('A',n,'Salom','queued')],[sms('A',n,'A'*161,'queued'),sms('A',n,'A'*161,'sent'),sms('A',n,'A'*161,'failed'),sms('A',n,'A'*161,'delivered'),sms('B',m,'','failed')],[sms('C','bad','Ö','queued'),sms('D',m,' ','queued'),sms('E',m,'B'*160,'queued'),sms('E',m,'B'*160,'queued')],[sms('Z',m,'A'*307,'sent'),sms('Q',n,'Bugun','queued')]]
valid="""def valid(s):
    return 2<=len(s)<=16 and s.startswith('+') and s[1]!='0' and s[1:].isascii() and s[1:].isdecimal()
"""
basic="""def basic(s):
    return all(c==' ' or c.isascii() and c.isalpha() for c in s)
"""
segment="""def segments(s):
    if not basic(s): return None
    if not s: return 0
    return 1 if len(s)<=160 else (len(s)+152)//153
"""
bank=[]
for path in sorted(ROOT.glob('*.txt')):
 for i,line in enumerate(path.read_text().splitlines(),1):
    title,prompt,body=line.split('|');topic=path.stem;files=[];setup='';pre='';ns={};calls=[]
    if topic=='11.6':
        params='f, q';intro='f — dars funksiyasi, q — izlanayotgan satr. Docstring yo‘q bo‘lsa tahlilda bo‘sh matn ishlating. ';files=[docfile];exec(docfile['code'],ns)
        pre='import doctest\nfrom hujjatlar import tanla\n';setup="s = f.__doc__ or ''\na = s.splitlines()";calls=[f"hisob(tanla({j}),'q')" for j in range(5)]
    elif topic=='12.1':
        params='a, q';intro='a — HTTP jurnalidagi yozuvlar: method, path, status, headers, body (satr yoki None). q — yo‘l. ';setup="codes = [r['status'] for r in a]";calls=['hisob'+repr((v,[A,A,A,B,B][j])) for j,v in enumerate(httpdata)]
    elif topic=='12.2':
        params='data, q, offset, limit';intro='data — oflayn Yelp javobi, businesses yozuvlar ro‘yxati, total — umumiy son. q — qidiruv satri; offset va limit nomanfiy. ';setup="a=data.get('businesses',[])\ntotal=data.get('total',0)";calls=['hisob'+repr(({'businesses':v,'total':[0,1,20,5,12][j]},['','x','Cafe','Toshkent','Farg‘ona'][j],[0,0,1,2,0][j],[0,1,3,2,5][j])) for j,v in enumerate(bizdata)]
    elif topic=='12.3':
        params='env, req, text, q, msg';intro='env — sinov muhit lug‘ati, req — zarur kalit nomlari, text — sodda .env matni, q — tanlangan nom, msg — jurnal satri. Bo‘sh va # bilan boshlanadigan satrlarni tashlang. Birinchi = da bo‘ling, kalit va qiymat chetlarini qirqing. Bo‘sh kalit yaroqsiz; takrorda oxirgi qiymat ustun. '
        setup="""lines=text.splitlines()
rows=[]
for i,line in enumerate(lines,1):
    key,sep,value=line.strip().partition('=')
    if sep and key.strip() and not key.startswith('#'):
        rows.append((i,key.strip(),value.strip()))
pairs=[(k,v) for i,k,v in rows]
vals=dict(pairs)"""
        calls=['hisob'+repr((en,req,s,['K','API_KEY','API_USER','K','B'][j],['','debug demo-A','abc123 abc','K bo‘sh','a z'][j])) for j,(en,req,s) in enumerate(envdata)]
    else:
        params='a, q';intro='a — SMS jurnali (sid, to, body, status), q — so‘rov satri. Oddiy lotin matni bu mashqlarda faqat A–Z, a–z va probellardan iborat. Xalqaro format: + va 1–15 ASCII raqami, birinchi raqam nol emas. '
        if 'valid(' in body:setup+=valid
        if 'basic(' in body or 'segments(' in body:setup+=basic
        if 'segments(' in body:setup+=segment
        if i==30:params+=', yubor'
        for j,a in enumerate(smsdata):
            arguments=repr(a)+','+repr(['','90 123 45 67',n,'C',m][j])
            if i==30:calls.append('(lambda log:(hisob('+arguments+',lambda to,body:(log.append((to,body)),len(log))[1]),log))([])')
            else:calls.append('hisob('+arguments+')')
    header=pre+'\ndef hisob('+params+'):\n'
    answer=body.replace('~','\n') if '~' in body or body.startswith('return ') else 'return '+body
    solution=header+indent((setup+'\n' if setup else '')+answer,'    ')+'\n'
    exec(solution.replace('from hujjatlar import tanla',''),ns)
    tests=[dict(call=c,expect=repr(eval(c,ns))) for c in calls]
    bank.append(dict(id=f'practice30-{topic}-v{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro+prompt),solution=solution,starter=header+'    pass\n',files=files,tests=tests,hint=None))
(ROOT/'bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2))
for t in bank:
 if len({c['expect'] for c in t['tests']})==1:print(t['id'])
