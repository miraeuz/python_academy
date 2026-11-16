"""Counting and grouping exercises for lesson 6.8. Expected values are authored separately."""
from html import escape
from textwrap import indent

TASKS = []
def exercise(name, title, args, prompt, body, *examples):
    header = f'def {name}({args}):'
    TASKS.append(dict(id='practice30-6.8-'+name, topic='6.8', collection='practice30',
        kind='func', name=name, lv=1+len(TASKS)//10, title=title, files=[], hint=None,
        prompt=f'<code>{header[4:-1]}</code>. '+escape(prompt)+' Natijani return orqali qaytaring.',
        starter=header+'\n    pass\n', solution=header+'\n'+indent(body,'    '),
        tests=[dict(call=name+'('+', '.join(map(repr,values))+')',expect=repr(result)) for values,result in examples]))

exercise('soz_sanoq','Qidiruvdagi kalit soʻzlar','gap','Matnni kichik harfga oʻtkazing va boʻshliqlar boʻyicha soʻzlarga ajrating. Har soʻz necha marta kelganini lugʻat qilib qaytaring. Tinish belgilari berilmaydi.','out={}\nfor word in gap.lower().split():\n    out[word]=out.get(word,0)+1\nreturn out',(('Non suv NON',),{'non':2,'suv':1}),(('   ',),{}),(('a a a',),{'a':3}))
exercise('hodisa','Xato kodlari hisoboti','kodlar','Faqat E bilan boshlanuvchi xabar kodlarini sanang. Natija koddan soniga mos lugʻat boʻlsin.','out={}\nfor code in kodlar:\n    if code.startswith("E"):\n        out[code]=out.get(code,0)+1\nreturn out',((['E1','OK','E1','E2'],),{'E1':2,'E2':1}),((['W1'],),{}),((['E'],),{'E':1}))
exercise('oylik','Sana boʻyicha oylik sanoq','sanalar','YYYY-MM-DD formatdagi har bir buyurtma sanasini YYYY-MM oyiga biriktiring. Har oyga tushgan buyurtmalar sonini qaytaring.','out={}\nfor date in sanalar:\n    month=date[:7]\n    out[month]=out.get(month,0)+1\nreturn out',((['2026-01-01','2026-01-31','2027-01-01'],),{'2026-01':2,'2027-01':1}),(([],),{}),((['2025-02-07'],),{'2025-02':1}))
exercise('qoldiq_guruhi','Taqsimlash savatlari','sonlar, k','k musbat. Har butun sonni k ga boʻlgandagi Python qoldigʻi bilan belgilangan savatga joylang. Faqat ishlatilgan savatlar va ularning sonini qaytaring.','out={}\nfor x in sonlar:\n    key=x%k\n    out[key]=out.get(key,0)+1\nreturn out',(([-1,2,3],3),{2:2,0:1}),(([],4),{}),(([4,8],1),{0:2}))
exercise('nom_uzun','Uzunlik boʻyicha yorliqlar','nomlar','Har bir nomni uzunligi bilan belgilangan guruhga kiriting. Guruh ichida dastlabki tartib va takrorlar saqlansin.','out={}\nfor name in nomlar:\n    out.setdefault(len(name),[]).append(name)\nreturn out',((['AB','x','CD'],),{2:['AB','CD'],1:['x']}),(([''],),{0:['']}),(([],),{}))
exercise('summa','Filiallar tushumi','yozuvlar','Har yozuv [filial, summa]. Musbat va manfiy yozuvlarni filial boʻyicha qoʻshing. Jami nol boʻlgan filial ham natijaga kiradi.','out={}\nfor branch,value in yozuvlar:\n    out[branch]=out.get(branch,0)+value\nreturn out',(([['A',5],['B',3],['A',-5]],),{'A':0,'B':3}),(([],),{}),(([['X',-2]],),{'X':-2}))
exercise('qiymat_sanoq','Baholar taqsimoti','jurnal','Jurnal ism → baho lugʻatidir. Qaysi bahodan nechta qoʻyilganini baho → son shaklida qaytaring.','out={}\nfor grade in jurnal.values():\n    out[grade]=out.get(grade,0)+1\nreturn out',(({'a':5,'b':4,'c':5},),{5:2,4:1}),(({},),{}),(({'x':3},),{3:1}))
exercise('bekat_navbati','Yoʻnalishdagi bekatlar tartibi','juftlar','Har yozuv [yoʻnalish, bekat]. Har yoʻnalish uchun bekat nomlarini kelgan tartibda, takrorlar bilan qaytaring.','out={}\nfor route,stop in juftlar:\n    out.setdefault(route,[]).append(stop)\nreturn out',(([['1','A'],['2','X'],['1','B']],),{'1':['A','B'],'2':['X']}),(([],),{}),(([['Q','K'],['Q','K']],),{'Q':['K','K']}))
exercise('nol_kun','Faol kunlar soni','yozuvlar','Har yozuv [sensor, kunlik oʻlchov]. Har sensorning noldan farqli oʻlchovlari sonini qaytaring. Faqat nol yuborgan sensor natijada 0 oladi.','out={}\nfor sensor,value in yozuvlar:\n    out[sensor]=out.get(sensor,0)+int(value!=0)\nreturn out',(([['a',0],['a',-2],['b',0]],),{'a':1,'b':0}),(([],),{}),(([['x',1],['x',3]],),{'x':2}))
exercise('ilk_satr','Har bo‘limning birinchi yozuvi','yozuvlar','Har yozuv [boʻlim, matn]. Boʻlimning faqat birinchi matnini qaytaring. Boʻsh matn ham yozuv hisoblanadi.','out={}\nfor group,text in yozuvlar:\n    out.setdefault(group,text)\nreturn out',(([['A',''],['A','yangi']],),{'A':''}),(([],),{}),(([['X','bir'],['Y','ikki']],),{'X':'bir','Y':'ikki'}))

exercise('ikki_marta','Aniq ikki nusxali hujjatlar','kodlar','Aynan ikki marta kelgan butun kodlarni oʻsish tartibida qaytaring.','from collections import Counter\ncounts=Counter(kodlar)\nreturn sorted([k for k in counts if counts[k]==2])',(([3,1,3,1,1,4,4],),[3,4]),(([],),[]),(([9,9],),[9]))
exercise('eng_kop','Eng ommabop tanlovlar','ovozlar','Eng koʻp ovoz yigʻgan barcha nomlarni alifbo tartibida qaytaring. Ovoz boʻlmasa boʻsh roʻyxat.','from collections import Counter\ncounts=Counter(ovozlar)\nif not counts: return []\nbest=max(counts.values())\nreturn sorted([k for k in counts if counts[k]==best])',((['B','A','B','A','X'],),['A','B']),(([],),[]),((['Q','Q'],),['Q']))
exercise('oxirgi_raqam','Har qurilmaning oxirgi signali','signallar','Har yozuv [qurilma, signal]. Har qurilma uchun oxirgi signal va jami signallar sonini [oxirgi, son] koʻrinishida qaytaring.','out={}\nfor key,value in signallar:\n    count=out.get(key,[None,0])[1]\n    out[key]=[value,count+1]\nreturn out',(([['A',8],['A',0],['B',3]],),{'A':[0,2],'B':[3,1]}),(([],),{}),(([['X',-2]],),{'X':[-2,1]}))
exercise('harorat','Stansiyalarning harorat oraligʻi','yozuvlar','Har yozuv [stansiya, harorat]. Har stansiyaning [minimum, maksimum] juftligini roʻyxat shaklida qaytaring.','out={}\nfor key,v in yozuvlar:\n    low,high=out.get(key,[v,v])\n    out[key]=[min(low,v),max(high,v)]\nreturn out',(([['A',-4],['A',-8],['B',2]],),{'A':[-8,-4],'B':[2,2]}),(([],),{}),(([['X',0],['X',3]],),{'X':[0,3]}))
exercise('ustozlar','Bir darsga turli ustozlar','yozuvlar','Yozuv [fan, ustoz]. Har fan uchun turli ustozlar sonini qaytaring.','groups={}\nfor subject,name in yozuvlar:\n    groups.setdefault(subject,set()).add(name)\nreturn {s:len(names) for s,names in groups.items()}',(([['IT','A'],['IT','A'],['IT','B']],),{'IT':2}),(([],),{}),(([['M','A'],['E','A']],),{'M':1,'E':1}))
exercise('juft_soni','Bir xil rangli juftlar','ranglar','Ranglar roʻyxatidan bir xil rangli buyumlarni juftlang. Har buyum bir marta ishlatiladi. Jami nechta juft chiqadi?','from collections import Counter\nreturn sum([n//2 for n in Counter(ranglar).values()])',((['q','q','q','o','o'],),2),(([],),0),((['a','a','a','a'],),2))
exercise('kamomad','Roʻyxatdagi yetishmagan nusxalar','kerak, bor','Bir kod takrorlansa bir necha nusxa kerak. Yetishmayotgan har kod va kamomad miqdorini lugʻat qilib qaytaring.','from collections import Counter\nreturn dict(Counter(kerak)-Counter(bor))',(([1,1,2],[1,3]),{1:1,2:1}),(([],[7]),{}),((['a','a'],[]),{'a':2}))
exercise('tartib_raqami','Har guruh ichidagi yozuv raqami','guruhlar','Har yozuv uchun uning oʻz guruhida nechanchi marta kelganini 1 dan boshlab roʻyxat qilib qaytaring.','seen={}\nout=[]\nfor g in guruhlar:\n    seen[g]=seen.get(g,0)+1\n    out.append(seen[g])\nreturn out',((['B','A','B','B','A'],),[1,1,2,3,2]),(([],),[]),((['x'],),[1]))
exercise('zichlik','Xonalardagi qatnashuv foizi','yozuvlar','Har yozuv [xona, 0 yoki 1]. 1 qatnashganlikni bildiradi. Har xona uchun qatnashuv foizini pastga yaxlitlangan butun son qilib qaytaring.','stats={}\nfor room,present in yozuvlar:\n    pair=stats.setdefault(room,[0,0])\n    pair[0]+=present\n    pair[1]+=1\nreturn {k:a*100//b for k,(a,b) in stats.items()}',(([['A',1],['A',0],['A',1],['B',0]],),{'A':66,'B':0}),(([],),{}),(([['X',1]],),{'X':100}))
exercise('bolim_raqam','Guruh boʻyicha raqamli katalog','yozuvlar','[boʻlim, buyum kodi] yozuvlaridan har boʻlim uchun takrorsiz, oʻsish tartibidagi raqamli katalog tuzing.','groups={}\nfor g,x in yozuvlar:\n    groups.setdefault(g,set()).add(x)\nreturn {g:sorted(xs) for g,xs in groups.items()}',(([['A',3],['A',1],['A',3]],),{'A':[1,3]}),(([],),{}),(([['X',0],['Y',2]],),{'X':[0],'Y':[2]}))

exercise('savdo_kesimi','Filial va mahsulot kesimida savdo','satrlar','Har yozuv [filial, mahsulot, dona]. Filial → mahsulot → jami dona shaklida ichma-ich lugʻat qaytaring. Qaytgan mahsulot manfiy yoziladi.','out={}\nfor branch,item,qty in satrlar:\n    items=out.setdefault(branch,{})\n    items[item]=items.get(item,0)+qty\nreturn out',(([['F','a',3],['F','a',-1],['B','a',4]],),{'F':{'a':2},'B':{'a':4}}),(([],),{}),(([['X','y',0]],),{'X':{'y':0}}))
exercise('bir_davomat','Guruhda takrorsiz kunlik davomat','satrlar','Har yozuv [guruh, kun, ism]. Har guruh va kun uchun turli oʻquvchilar sonini ichma-ich lugʻatda qaytaring.','out={}\nseen=set()\nfor group,day,name in satrlar:\n    key=(group,day,name)\n    if key not in seen:\n        seen.add(key)\n        days=out.setdefault(group,{})\n        days[day]=days.get(day,0)+1\nreturn out',(([['A',1,'Ali'],['A',1,'Ali'],['A',2,'Ali']],),{'A':{1:1,2:1}}),(([],),{}),(([['X',1,'A'],['X',1,'B']],),{'X':{1:2}}))
exercise('mahalliy_golib','Har boʻlimning eng faol vakili','satrlar','Har yozuv [boʻlim, vakil, ball]. Vakilning ballarini jamlang. Har boʻlimda eng katta jami ball egasini, tenglikda alifbo boʻyicha birinchisini qaytaring.','totals={}\nfor group,name,score in satrlar:\n    scores=totals.setdefault(group,{})\n    scores[name]=scores.get(name,0)+score\nout={}\nfor group,scores in totals.items():\n    best=max(scores.values())\n    out[group]=min([name for name in scores if scores[name]==best])\nreturn out',(([['X','B',3],['X','A',1],['X','A',2]],),{'X':'A'}),(([],),{}),(([['Y','Z',-2],['Y','A',-5]],),{'Y':'Z'}))
exercise('qayta_xarid','Qayta xarid qilgan mijozlar','satrlar','Har yozuv [mijoz, chek kodi]. Kamida ikkita turli chek kodi bor mijozlarni alifbo tartibida qaytaring. Bir chek bir necha yozuvda kelishi mumkin.','checks={}\nfor user,receipt in satrlar:\n    checks.setdefault(user,set()).add(receipt)\nreturn sorted([u for u,ids in checks.items() if len(ids)>=2])',(([['A',1],['A',1],['B',2],['B',3]],),['B']),(([],),[]),(([['X',1],['X',2]],),['X']))
exercise('hisob_juft','Maqsad summali chipta juftlari','narxlar, maqsad','Turli indekslardagi ikki chipta yigʻindisi maqsadga teng boʻladigan tartibsiz juftlar sonini qaytaring. Narxi teng chiptalar alohida hisoblanadi.','seen={}\npairs=0\nfor x in narxlar:\n    pairs+=seen.get(maqsad-x,0)\n    seen[x]=seen.get(x,0)+1\nreturn pairs',(([2,2,2,2],4),6),(([1,3,3,5],4),2),(([],0),0))
exercise('uzluksiz','Balansi teng davrlar','ozgarishlar','Kunlik butun oʻzgarishlar berilgan. Yigʻindisi nol boʻlgan boʻsh boʻlmagan uzluksiz davrlar sonini toping.','seen={0:1}\nbalance=0\ncount=0\nfor change in ozgarishlar:\n    balance+=change\n    count+=seen.get(balance,0)\n    seen[balance]=seen.get(balance,0)+1\nreturn count',(([1,-1,0],),3),(([0,0,0],),6),(([],),0))
exercise('anagram_savat','Bir xil harflardan tuzilgan yorliqlar','sozlar','Faqat kichik lotin harflari beriladi. Har guruh kaliti soʻzning saralangan harflari boʻlsin. Qiymati shu guruhdagi asl soʻzlar roʻyxati, kirish tartibida va takrorlari bilan.','groups={}\nfor word in sozlar:\n    signature="".join(sorted(word))\n    groups.setdefault(signature,[]).append(word)\nreturn groups',((['nok','kon','ol','lo'],),{'kno':['nok','kon'],'lo':['ol','lo']}),(([],),{}),((['a','a',''],),{'a':['a','a'],'':['']}))
exercise('sessiya','Xizmat oynalarini sanash','satrlar, tanaffus','[foydalanuvchi, minut] yozuvlari vaqt tartibida. Bir foydalanuvchining birinchi yozuvi yoki avvalgi yozuvidan farqi tanaffusdan qatʼiy katta yozuv yangi sessiya boshlaydi. Har foydalanuvchi sessiyalari sonini qaytaring.','last={}\ncounts={}\nfor user,time in satrlar:\n    if user not in last or time-last[user]>tanaffus:\n        counts[user]=counts.get(user,0)+1\n    last[user]=time\nreturn counts',(([['A',1],['B',2],['A',6],['A',12]],5),{'A':2,'B':1}),(([],3),{}),(([['X',4],['X',4]],0),{'X':1}))
exercise('takror_masofa','Har kodning eng qisqa qaytish oraligʻi','oqim','Kamida ikki marta kelgan har kod uchun ikki kelish indekslari orasidagi eng kichik musbat farqni qaytaring.','last={}\nout={}\nfor i in range(len(oqim)):\n    code=oqim[i]\n    if code in last:\n        gap=i-last[code]\n        out[code]=min(out.get(code,gap),gap)\n    last[code]=i\nreturn out',((['A','B','B','A','A'],),{'A':1,'B':1}),((['x','y','x'],),{'x':2}),(([],),{}))
exercise('yoqolgan_soat','Xona boʻyicha eng gavjum soat','satrlar','[xona, soat, kirganlar] yozuvlarida soat 0..23, kirganlar soni manfiy emas. Bir xil xona va soatdagi sonlarni qoʻshing. Har xonaning qayd etilgan soatlari orasida eng gavjumini qaytaring. Tenglikda ertaroq soat tanlanadi.','groups={}\nfor room,hour,n in satrlar:\n    hours=groups.setdefault(room,{})\n    hours[hour]=hours.get(hour,0)+n\nout={}\nfor room,hours in groups.items():\n    best=max(hours.values())\n    out[room]=min([h for h in hours if hours[h]==best])\nreturn out',(([['A',10,4],['A',8,2],['A',8,2]],),{'A':8}),(([],),{}),(([['X',17,0],['Y',12,8]],),{'X':17,'Y':12}))
assert len(TASKS)==30

# A fourth case stays behind the three examples displayed in the editor.
extra_cases = [
    ((' olma   OLMA nok NOK ',),{'olma':2,'nok':2}),
    ((['e1','ERROR','E0','E0'],),{'ERROR':1,'E0':2}),
    ((['2024-02-29','2025-02-28'],),{'2024-02':1,'2025-02':1}),
    (([-4,-2,1,4],3),{2:1,1:3}),
    ((['a','','b'],),{1:['a','b'],0:['']}),
    (([['Y',-7],['Y',2]],),{'Y':-5}),
    (({'x':0,'y':0},),{0:2}),
    (([['a','p'],['b','p'],['a','q']],),{'a':['p','q'],'b':['p']}),
    (([['T',0],['T',0]],),{'T':0}),
    (([['a','x'],['b','y'],['b','z']],),{'a':'x','b':'y'}),
    (([0,0,-1,-1,-1],),[0]),
    ((['Z','A','M'],),['A','M','Z']),
    (([['S',5],['T',2],['S',5]],),{'S':[5,2],'T':[2,1]}),
    (([['q',4],['q',4],['q',-1]],),{'q':[-1,4]}),
    (([['a','x'],['b','x'],['b','y']],),{'a':1,'b':2}),
    ((['A','B','C'],),0),
    (([2,2,2],[2,2,2,2]),{}),
    ((['X','Y','X','Z','Y'],),[1,1,2,1,2]),
    (([['Q',0],['Q',0],['R',1]],),{'Q':0,'R':100}),
    (([['q',-1],['q',0],['q',-1]],),{'q':[-1,0]}),
    (([['A','p',3],['A','q',1],['A','p',-3]],),{'A':{'p':0,'q':1}}),
    (([['A',1,'a'],['B',1,'a']],),{'A':{1:1},'B':{1:1}}),
    (([['A','Z',5],['A','B',0],['A','Z',-6]],),{'A':'B'}),
    (([['Y',1],['X',1],['X',2],['Y',2]],),['X','Y']),
    (([-1,0,1,1],0),2),
    (([2,2,-2,-2],),2),
    ((['ab','aab','baa'],),{'ab':['ab'],'aab':['aab','baa']}),
    (([['u',0],['u',5],['v',6],['u',11]],5),{'u':2,'v':1}),
    (([1,2,3,1,2,1],),{1:2,2:3}),
    (([['q',4,1],['q',9,1],['q',9,1]],),{'q':9}),
]
for task,(args,expected) in zip(TASKS,extra_cases,strict=True):
    task['tests'].append(dict(call=task['name']+'('+', '.join(map(repr,args))+')',expect=repr(expected)))
