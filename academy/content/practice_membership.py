"""3.5. Alias fixtures deliberately pass the same live object to the learner."""
from html import escape

TASKS = []
def lab(title, args, prompt, expr, cases):
    n=len(TASKS)+1
    sig=f'def yechim({args}):'
    tests=[]
    for inputs, result in cases:
        # Raw calls express alias relationships that separate literal arguments cannot.
        call=inputs if isinstance(inputs,str) else 'yechim('+', '.join(map(repr,inputs))+')'
        tests.append(dict(call=call,expect=repr(result)))
    TASKS.append(dict(id=f'practice30-3.5-i{n:02}',topic='3.5',kind='func',name='yechim',
        collection='practice30',lv=1+(n-1)//10,title=title,prompt=escape(prompt)+' <code>'+escape(sig[4:-1])+'</code>.',
        starter=sig+'\n    pass\n',solution=sig+'\n    return '+expr+'\n',tests=tests,files=[],hint=None))

lab('Mehmon taklifnomasi','ism, mehmonlar','Ism mehmonlar roʻyxatida aynan borligini qaytaring.','ism in mehmonlar',[(('Ali',['Ali']),True),(('ali',['Ali']),False),(('Al',['Ali']),False),(('A',[]),False)])
lab('Chiptada belgi qidirish','kod, belgi','Bitta belgi chipta satrida uchrasa True.','belgi in kod',[(('A-07','-'),True),(('007','7'),True),(('','A'),False),(('Ab','a'),False)])
lab('Band boʻlmagan raqam','raqam, band','Raqam band oʻrinlar toʻplamiga kirmasa True.','raqam not in band',[((0,set()),True),((3,{1,3}),False),((5,{1}),True),((1,{1}),False)])
lab('Soʻrov kelganmi','x','Qiymat None boʻlsa False, boshqa har qanday qiymatda True.','x is not None',[((None,),False),((0,),True),((False,),True),(("",),True)])
lab('Lugʻatda fan kodi','kod, fanlar','Kod lugʻatning kalitlari orasida boʻlsa True.','kod in fanlar',[(('IT',{'IT':'Python'}),True),(('Python',{'IT':'Python'}),False),(('A',{}),False),(('',{'':0}),True)])
lab('Tanlangan jadval kuni','kun','Kun satri aynan Du, Chor yoki Ju boʻlsa True.','kun in ("Du","Chor","Ju")',[(('Du',),True),(('Ch',),False),(('',),False),(('Ju',),True)])
lab('Xabarda ibora','matn, ibora','Ibora matnda uzluksiz uchrashini tekshiring. Boʻsh ibora ham topiladi.','ibora in matn',[(('IT kurs','T k'),True),(('IT kurs','Ik'),False),(('',''),True),(('Mirae','mirae'),False)])
lab('Bir obyektning ikki nomi','a, b','Ikkita roʻyxat aynan bitta obyektga ishora qilsa True.','a is b',[('(lambda x: yechim(x,x))([])',True),(([],[]),False),(([1],[1]),False),('(lambda x: yechim(x,x))([0])',True)])
lab('Hali berilmagan javob','x','Faqat None qiymati javobsiz deb hisoblanadi. Javobsiz boʻlsa True.','x is None',[((False,),False),((None,),True),(([],),False),(('',),False)])
lab('Toʻxtash belgisi','c','c bitta belgi. U nuqta, soʻroq yoki undov boʻlsa True.','c in ".?!"',[(('?',),True),((',',),False),(('!',),True),((' ',),False)])
lab('Tarif nomi mavjudmi','nom, tariflar','Lugʻat qiymatlari tarif nomlari. Nom qiymatlar orasida bormi?','nom in tariflar.values()',[(('A',{'A':'B'}),False),(('B',{'A':'B'}),True),(('',{}),False),(('',{'x':''}),True)])
lab('Ruxsat va istisno','kod, ruxsat, blok','Kod ruxsat roʻyxatida boʻlib, blok roʻyxatida boʻlmasa True.','kod in ruxsat and kod not in blok',[(('A',['A'],[]),True),(('A',['A'],['A']),False),(('X',[],[]),False),(('B',['A'],['B']),False)])
lab('Aynan False javobi','x','Faqat mantiqiy False ni rad javobi deb taning. 0 va None rad javobi hisoblanmaydi.','x is False',[((False,),True),((0,),False),((None,),False),((True,),False)])
lab('Qaysi katalogda','kod, a, b','Kod faqat bitta katalogda mavjud boʻlsa True.','(kod in a) != (kod in b)',[((1,[1],[]),True),((1,[],[1]),True),((1,[1],[1]),False),((1,[],[]),False)])
lab('Butun soʻzni filtrlash','s, soz','Soʻz satrdagi boʻshliqlar bilan ajratilgan soʻzlar orasida aynan bormi? Belgilar registrini saqlang.','soz in s.split()',[(('kitob daftar','kitob'),True),(('kitob','kit'),False),(('',''),False),(('A  B','B'),True)])
lab('Teng nusxalar','a, b','Ikkita roʻyxat mazmunan teng, ammo alohida obyekt boʻlsa True.','a == b and a is not b',[(([],[]),True),('(lambda x: yechim(x,x))([1])',False),(([1],[2]),False),(([0],[0]),True)])
lab('Oʻchirilmagan sozlama','kalit, d','Kalit bor va unga biriktirilgan qiymat None boʻlmasa True.','kalit in d and d[kalit] is not None',[(('x',{}),False),(('x',{'x':None}),False),(('x',{'x':0}),True),(('k',{'k':False}),True)])
lab('Unli bilan boshlangan kod','s','Satr inglizcha aeiou yoki AEIOU harflaridan biri bilan boshlansa True. Boʻsh satrda False.','bool(s) and s[0] in "aeiouAEIOU"',[(('',),False),(('IT',),True),(('kassa',),False),(('olma',),True)])
lab('Roʻyxatda roʻyxat','qator, jadval','Jadval roʻyxatlar roʻyxati. Qator qiymat boʻyicha toʻliq satr sifatida bormi?','qator in jadval',[(([1,2],[[1,2],[3]]),True),(([1],[[1,2]]),False),(([],[[]]),True),(([],[]),False)])
lab('Juftlik kalitli jadval','guruh, kun, jadval','(guruh,kun) korteji jadval lugʻatining kaliti boʻlsa True.','(guruh,kun) in jadval',[(('A','Du',{('A','Du'):0}),True),(('A','Du',{('Du','A'):1}),False),(('B','Ju',{}),False),(('B','Ju',{('B','Ju'):None}),True)])
lab('Ikki xil moslik hisoboti','a, b','Ikki roʻyxat uchun (aynan bitta obyektmi, mazmuni tengmi) juftini qaytaring.','(a is b,a==b)',[('(lambda x: yechim(x,x))([2])',(True,True)),(([2],[2]),(False,True)),(([1],[2]),(False,False)),(([],[]),(False,True))])
lab('Asl hujjat papkadami','hujjat, papka','Papka ichida aynan shu roʻyxat obyekti bormi? Bir xil mazmunli nusxa yetarli emas.','any(item is hujjat for item in papka)',[('(lambda x: yechim(x,[[],x]))([1])',True),(([1],[[1]]),False),(([],[]),False),('(lambda x: yechim(x,[x]))([])',True)])
lab('Yoʻq kalit va boʻsh qiymat','d, k','Kalit topilmasa YOQ, mavjud qiymat None boʻlsa BOSH, boshqa qiymat boʻlsa BOR yozing.','"YOQ" if k not in d else "BOSH" if d[k] is None else "BOR"',[(({},'a'),'YOQ'),(({'a':None},'a'),'BOSH'),(({'a':False},'a'),'BOR'),(({'a':''},'a'),'BOR')])
lab('Man etilgan belgilar soni','s, taqiq','Satrning har bir belgisi taqiq satrida boʻlsa bir marta sanang. Taqiqdagi takror hisobni oshirmaydi.','sum(c in taqiq for c in s)',[(('ABBA','BB'),2),(('A',''),0),(('','abc'),0),(('!?!','!?'),3)])
lab('Birinchi begona mahsulot','savat, katalog','Savatdagi ketma-ketlikdan katalogda yoʻq birinchi kodni qaytaring. Kodlar satr. Hammasi bor boʻlsa None.','next((k for k in savat if k not in katalog),None)',[((['A','B','C'],{'A'}),'B'),(([],set()),None),(([''],set()),''),((['X','X'],{'X'}),None)])
lab('Nusxa va aslning oʻrni','x, qatorlar','Aynan x obyektining birinchi 0 asosli indeksini qaytaring. Faqat teng nusxalar yoki boʻsh roʻyxatda −1.','next((i for i,v in enumerate(qatorlar) if v is x),-1)',[('(lambda x: yechim(x,[[1],x]))([1])',1),(([1],[[1]]),-1),('(lambda x: yechim(x,[x,x]))([])',0),(([],[]),-1)])
lab('Ikki guruhga umumiy ismlar','a, b','Ikkala roʻyxatda bor ismlarni a dagi tartibda, a dagi takrorlari bilan qaytaring.','[ism for ism in a if ism in b]',[((['A','B','A'],['B','A']),['A','B','A']),((['Ali'],['ali']),[]),(([],['B']),[]),((['C','D'],['D','D']),['D'])])
lab('Belgini aniq topish','qator','Qatorda mantiqiy True obyekti uchrasa True qaytaring. 1 sonining oʻzi yetarli emas.','any(v is True for v in qator)',[(([1],),False),(([0,True],),True),(([],),False),(([None,False],),False)])
lab('Qaydni tasniflash','x, qatorlar','Roʻyxatlar ichida aynan x boʻlsa ASL, faqat mazmunan teng nusxa boʻlsa NUSXA, ikkalasi ham boʻlmasa YOQ qaytaring.','"ASL" if any(v is x for v in qatorlar) else "NUSXA" if x in qatorlar else "YOQ"',[('(lambda x: yechim(x,[[1],x]))([1])','ASL'),(([1],[[1]]),'NUSXA'),(([2],[[1]]),'YOQ'),(([],[]),'YOQ')])
lab('Imtihonga kirish tekshiruvi','kod, ruxsat, qaror','Kod ruxsat roʻyxatida boʻlmasa ROYXATDA YOQ. Aks holda qaror None uchun KUTING, True uchun KIRING, False uchun RAD qaytaring.','"ROYXATDA YOQ" if kod not in ruxsat else "KUTING" if qaror is None else "KIRING" if qaror is True else "RAD"',[(('A',[],True),'ROYXATDA YOQ'),(('A',['A'],None),'KUTING'),(('A',['A'],True),'KIRING'),(('A',['A'],False),'RAD')])
