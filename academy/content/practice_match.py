"""4.3: literal, alternative, guarded and structural patterns."""
from html import escape

TASKS = []
def lab(title, prompt, branches, cases):
    n=len(TASKS)+1
    source='def yechim(x):\n    match x:\n'
    for pattern, expression in branches:
        source+=f'        case {pattern}:\n            return {expression}\n'
    TASKS.append(dict(id=f'practice30-4.3-m{n:02}',topic='4.3',kind='func',name='yechim',
        collection='practice30',lv=1+(n-1)//10,title=title,prompt=escape(prompt+' match-case yordamida yeching.'),
        starter='def yechim(x):\n    match x:\n        case _:\n            pass\n',
        solution=source,tests=[dict(call=f'yechim({v!r})',expect=repr(y)) for v,y in cases],files=[],hint=None))

def labels(title,prompt,branches,cases):
    lab(title,prompt,[(p,repr(s)) for p,s in branches],cases)

labels('Lift tugmasi yozuvi','Butun qavat raqami 0 uchun KIRISH, 1 uchun DARS, boshqa raqam uchun QAVAT yozing.',[('0','KIRISH'),('1','DARS'),('_','QAVAT')],[(0,'KIRISH'),(1,'DARS'),(-1,'QAVAT'),(3,'QAVAT')])
labels('Rangli svetofor buyruqlari','qizil uchun TOXTA, sariq uchun KUT, yashil uchun YUR, boshqa satr uchun XATO yozing.',[('"qizil"','TOXTA'),('"sariq"','KUT'),('"yashil"','YUR'),('_','XATO')],[('qizil','TOXTA'),('yashil','YUR'),('sariq','KUT'),('Qizil','XATO')])
labels('Kurs menyusi tugmalari','1 uchun DARS, 2 uchun MASHQ, 3 uchun TEST, boshqa butun sonda MENYU yozing.',[('1','DARS'),('2','MASHQ'),('3','TEST'),('_','MENYU')],[(1,'DARS'),(2,'MASHQ'),(3,'TEST'),(0,'MENYU')])
labels('Smena harfi','A yoki B uchun KUN, C uchun TUN, boshqasida YOQ qaytaring.',[('"A" | "B"','KUN'),('"C"','TUN'),('_','YOQ')],[('A','KUN'),('B','KUN'),('C','TUN'),('a','YOQ')])
labels('Hafta oxiri chiptasi','Butun kun raqami 6 yoki 7 uchun DAM, 1..5 uchun ISH, qolganida XATO.',[('6 | 7','DAM'),('1 | 2 | 3 | 4 | 5','ISH'),('_','XATO')],[(1,'ISH'),(6,'DAM'),(7,'DAM'),(8,'XATO')])
labels('Boʻsh ariza belgisi','None uchun KELMAGAN, boʻsh satr uchun BOSH, boshqa qiymatda BOR yozing.',[('None','KELMAGAN'),('""','BOSH'),('_','BOR')],[(None,'KELMAGAN'),('','BOSH'),(' ','BOR'),(0,'BOR')])
labels('Davomat tasdiqlagichi','True uchun HA, False uchun YOQ, qolgan qiymatlarda NOMALUM. 0 va 1 ham NOMALUM.',[('True','HA'),('False','YOQ'),('_','NOMALUM')],[(True,'HA'),(False,'YOQ'),(0,'NOMALUM'),(1,'NOMALUM'),(None,'NOMALUM')])
lab('Konvert vazni tarifi','S, M, L kodlari uchun mos ravishda 5, 8, 12 ni, nomaʼlum kodga None qaytaring.',[('"S"','5'),('"M"','8'),('"L"','12'),('_','None')],[('S',5),('M',8),('L',12),('',None)])
labels('Arxiv fayli toifasi','pdf va txt uchun MATN, png va jpg uchun RASM, boshqa kengaytmaga BOSHQA.',[('"pdf" | "txt"','MATN'),('"png" | "jpg"','RASM'),('_','BOSHQA')],[('txt','MATN'),('jpg','RASM'),('png','RASM'),('zip','BOSHQA')])
lab('Ovoz boshqaruvi qadami','buyruq + boʻlsa 1, - boʻlsa −1, boshqa satrda 0 qaytaring.',[('"+"','1'),('"-"','-1'),('_','0')],[('+',1),('-',-1),('',0),('++',0)])
labels('Ballga daraja tanlash','Butun ball 0..100 tashqarisida XATO, 90 dan boshlab A, 60 dan boshlab B, qolganida C.',[('n if not 0<=n<=100','XATO'),('n if n>=90','A'),('n if n>=60','B'),('_','C')],[(-1,'XATO'),(59,'C'),(60,'B'),(90,'A'),(101,'XATO')])
labels('Qoldiq uchun buyurtma','Butun qoldiq manfiy boʻlsa XATO, nol boʻlsa TUGADI, 1..4 boʻlsa OZ, boshqasida YETARLI.',[('n if n<0','XATO'),('0','TUGADI'),('n if n<5','OZ'),('_','YETARLI')],[(-1,'XATO'),(0,'TUGADI'),(4,'OZ'),(5,'YETARLI')])
lab('Ikki maydonli posilka','Roʻyxat aynan [nom,dona] shaklida boʻlsa dona ni qaytaring. Qolgan uzunliklar uchun None.',[('[nom,dona]','dona'),('_','None')],[(['Non',0],0),([],None),(['A'],None),(['Sut',8],8)])
lab('Birinchi va qolgan bekatlar','Roʻyxatdagi birinchi bekat va qolgan bekatlarni (birinchi,qolgan roʻyxat) shaklida bering. Boʻsh boʻlsa None.',[('[bosh,*qolgan]','(bosh,qolgan)'),('_','None')],[([],None),(['A'],('A',[])),(['A','B'],('A',['B'])),(['X','X','Y'],('X',['X','Y']))])
labels('Nuqtaning oʻqdagi oʻrni','x ikki sonli roʻyxat. [0,0] uchun MARKAZ, y=0 uchun X, x=0 uchun Y, boshqa nuqta uchun MAYDON.',[('[0,0]','MARKAZ'),('[_,0]','X'),('[0,_]','Y'),('_','MAYDON')],[([0,0],'MARKAZ'),([3,0],'X'),([0,-2],'Y'),([1,1],'MAYDON')])
lab('Oyna oʻlchami','Ikki musbat butun sonli roʻyxat uchun yuzani qaytaring. Kirish butun sonlar roʻyxati. Notoʻgʻri shakl yoki oʻlchamda None.',[('[w,h] if w>0 and h>0','w*h'),('_','None')],[([2,3],6),([0,5],None),([3],None),([1,1],1)])
lab('Buyruq bilan siljish','[oldinga,n] uchun n, [orqaga,n] uchun −n, [tur] uchun 0, boshqasiga None. Buyruq matn, n butun son.',[('["oldinga",n]','n'),('["orqaga",n]','-n'),('["tur"]','0'),('_','None')],[(['oldinga',3],3),(['orqaga',2],-2),(['tur'],0),(['tur',1],None)])
lab('Ism maydonini ochish','Lugʻatda ism kaliti boʻlsa uning qiymatini, aks holda NOMI YOQ satrini qaytaring. Qoʻshimcha kalitlarga ruxsat bor.',[('{"ism": nom}','nom'),('_','"NOMI YOQ"')],[({},'NOMI YOQ'),({'ism':''},''),({'ism':'Ali','id':1},'Ali'),({'nom':'A'},'NOMI YOQ')])
lab('Qatorning ikki cheti','Kamida ikki elementli roʻyxatdan (birinchi,oxirgi) ni qaytaring. Yetarli element boʻlmasa None.',[('[a,*_,b]','(a,b)'),('_','None')],[([1,2],(1,2)),(['A','B','C'],('A','C')),([2],None),([],None)])
labels('Matnli soʻrov bayrogʻi','Satr boʻsh boʻlsa BOSH, aynan ? boʻlsa YORDAM, boshqa savol belgisi bilan tugagan satr boʻlsa SAVOL, aks holda XABAR.',[('""','BOSH'),('"?"','YORDAM'),('s if s.endswith("?")','SAVOL'),('_','XABAR')],[('','BOSH'),('?','YORDAM'),('Qani?','SAVOL'),('Ha','XABAR')])
lab('Kichik amallar pulti','[amal,a,b] shaklida sonlar beriladi. Amal +, -, * yoki / boʻlsa natijani, nolga boʻlish va boshqa holatda None qaytaring.',[('["+",a,b]','a+b'),('["-",a,b]','a-b'),('["*",a,b]','a*b'),('["/",a,b] if b!=0','a/b'),('_','None')],[(['+',2,3],5),(['-',2,3],-1),(['*',2,3],6),(['/',5,2],2.5),(['/',1,0],None),(['?'],None)])
labels('Chegirma navbati','[tur,summa] beriladi. talaba yoki ustoz uchun summa kamida 100 boʻlsa MAXSUS, boshqa har qanday turga summa kamida 200 boʻlsa KATTA, qolganida ODDIY.',[('["talaba" | "ustoz",n] if n>=100','MAXSUS'),('[_,n] if n>=200','KATTA'),('_','ODDIY')],[(['ustoz',200],'MAXSUS'),(['talaba',99],'ODDIY'),(['mehmon',200],'KATTA'),(['mehmon',199],'ODDIY')])
lab('Quti ichidagi koordinata','[nuqta,[x,y]] shaklida boʻlsa (x,y) ni qaytaring. Birinchi maydon aynan "nuqta" boʻlsin. Boshqa shaklda None.',[('["nuqta",[a,b]]','(a,b)'),('_','None')],[(['nuqta',[0,1]],(0,1)),(['nuqta',[1]],None),(['x',[1,2]],None),(['nuqta',[-2,3]],(-2,3))])
lab('Savatning turli yozuvlari','[dona,narx] uchun koʻpaytma, [dona,narx,chegirma] uchun koʻpaytmadan chegirmani ayiring. Sonlar butun, boshqa uzunlikka None.',[('[n,p]','n*p'),('[n,p,c]','n*p-c'),('_','None')],[([2,5],10),([2,5,3],7),([],None),([0,9,0],0)])
lab('Hisobot soʻrovini ochish','Lugʻatda amal="jami" va sonlar roʻyxati boʻlsa uning yigʻindisi, amal="soni" va shu roʻyxat boʻlsa uzunligi qaytsin. Kerakli maydon yoʻq yoki amal boshqa boʻlsa None. sonlar mavjud boʻlsa roʻyxat.',[('{"amal":"jami","sonlar":a}','sum(a)'),('{"amal":"soni","sonlar":a}','len(a)'),('_','None')],[({'amal':'jami','sonlar':[2,5]},7),({'amal':'soni','sonlar':[]},0),({'amal':'jami'},None),({'amal':'x','sonlar':[1]},None)])
labels('Uchburchak kartochkasi','Uch butun tomonli roʻyxat beriladi. Musbat boʻlmagan tomon yoki uchburchak tengsizligi buzilsa XATO. Uch tomon teng boʻlsa TENG, aynan ikkitasi teng boʻlsa IKKI, aks holda TURLI.',[('[a,b,c] if min(a,b,c)<=0 or 2*max(a,b,c)>=a+b+c','XATO'),('[a,b,c] if a==b==c','TENG'),('[a,b,c] if a==b or b==c or a==c','IKKI'),('_','TURLI')],[([1,2,3],'XATO'),([2,2,2],'TENG'),([3,4,3],'IKKI'),([3,4,5],'TURLI')])
lab('Juft buyruqli konveyer','[ol,a,ber,b] shaklida a−b, [ol,a] shaklida a, [ber,b] shaklida −b qaytaring. Feʼllar satr, miqdorlar butun. Boshqa ketma-ketlikka None.',[('["ol",a,"ber",b]','a-b'),('["ol",a]','a'),('["ber",b]','-b'),('_','None')],[(['ol',7,'ber',4],3),(['ber',3],-3),(['ol',0],0),(['ber',2,'ol',3],None)])
lab('Oraliq bekatlarning soni','Roʻyxat kamida ikki bekatdan iborat va boshi hamda oxiri bir xil boʻlsa oradagi bekatlar sonini qaytaring. Aks holda None.',[('[a,*orta,b] if a==b','len(orta)'),('_','None')],[(['A','A'],0),(['A','B','C','A'],2),(['X'],None),(['A','B'],None)])
labels('Laboratoriya qurilmasi javobi','Lugʻatda xato kaliti boʻlsa XATO ustun. Aks holda qiymat kaliti None boʻlsa KUT, son nol boʻlsa NOL, boshqa son boʻlsa OLINDI. Kalit boʻlmasa FORMAT. qiymat son yoki None.',[('{"xato":_}','XATO'),('{"qiymat":None}','KUT'),('{"qiymat":0}','NOL'),('{"qiymat":_}','OLINDI'),('_','FORMAT')],[({'xato':False,'qiymat':4},'XATO'),({'qiymat':None},'KUT'),({'qiymat':0},'NOL'),({'qiymat':-3},'OLINDI'),({},'FORMAT')])
lab('Buyurtma yozuvini tekshirish','[sotuv, {kod, dona, narx}] yozuvida birinchi element "sotuv", kod boʻsh boʻlmagan satr, dona musbat butun va narx manfiy boʻlmagan butun boʻlsin. Mos kelsa (kod,jami narx), qolganida None. Mavjud maydonlar koʻrsatilgan turlarda beriladi.',[('["sotuv",{"kod":k,"dona":n,"narx":p}] if k and n>0 and p>=0','(k,n*p)'),('_','None')],[(['sotuv',{'kod':'A','dona':3,'narx':4}],('A',12)),(['sotuv',{'kod':'B','dona':1,'narx':0}],('B',0)),(['sotuv',{'kod':'','dona':1,'narx':2}],None),(['sotuv',{'kod':'A','narx':2}],None),(['sotuv',{'kod':'X','dona':0,'narx':4}],None)])
