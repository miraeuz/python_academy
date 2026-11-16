"""2.7 – exercises take Python values directly, preserving the input types."""
from html import escape

TASKS = []
def add(title, args, prompt, expr, cases):
    signature = f'def yechim({args}):'
    number = len(TASKS) + 1
    TASKS.append(dict(id=f'practice30-2.7-t{number:02}', topic='2.7', kind='func', name='yechim',
        collection='practice30', lv=1+(number-1)//10, title=title,
        prompt=escape(prompt)+' <code>'+escape(signature[4:-1])+'</code>.',
        starter=signature+'\n    pass\n', solution=signature+'\n    return '+expr+'\n',
        tests=[dict(call='yechim('+', '.join(repr(v) for v in args_tuple)+')',expect=repr(expected))
               for args_tuple,expected in cases], files=[], hint=None))

def one(title,prompt,expr,cases):
    add(title,'x',prompt,expr,[((value,),answer) for value,answer in cases])

one('Qiymat pasporti','Qiymatning Python tur nomini satr qilib qaytaring. type(x).__name__ tur nomini beradi.','type(x).__name__',[(0,'int'),(False,'bool'),('0','str'),(0.0,'float')])
one('Chipta kodi matnmi','Kod satr sifatida kelgan boʻlsa True qaytaring.','isinstance(x,str)',[('007',True),(7,False),('',True),(None,False)])
one('Ishtirok belgisi','Faqat mantiqiy qiymatga True qaytaring.','type(x) is bool',[(1,False),(True,True),(False,True),('False',False)])
one('Baholanmagan urinish','Faqat qiymat hali berilmaganida (None) True qaytaring.','x is None',[(None,True),(0,False),('',False),(False,False)])
one('Kasrli oʻlchov turi','Oʻlchov float koʻrinishida berilganini tekshiring. 5.0 ham float.','type(x) is float',[(5.0,True),(5,False),(-0.25,True),('5.0',False)])
one('Guruh roʻyxati formati','Faqat list shaklida yuborilgan guruh uchun True qaytaring.','type(x) is list',[([],True),((),False),(['Ali'],True),({'Ali'},False)])
one('Profil maydonlari','Qiymat lugʻat boʻlsa True qaytaring.','type(x) is dict',[({},True),(set(),False),({'ism':'Ali'},True),([],False)])
one('Kortej qutisi','Qiymatni bitta elementli kortej ichiga joylang.','(x,)',[(2,(2,)),('02',('02',)),(None,(None,)),((1,2),((1,2),))])
one('Yozuvni ikki marta bosish','x — satr. Uni ikki marta ketma-ket yozilgan bitta satr sifatida qaytaring.','x*2',[('0','00'),('A','AA'),('',''),('01','0101')])
one('Butun donani ajratish','Faqat aniq int turiga True qaytaring. bool alohida tur hisoblanadi.','type(x) is int',[(0,True),(True,False),(3.0,False),(-2,True)])
add('Ikki ustun turi','a, b','Ikkala qiymatning aniq turi bir xil boʻlsa True qaytaring.','type(a) is type(b)',[((0,False),False),((1,2),True),((1,1.0),False),(("1",""),True)])
add('Qoʻshishning ikki maʼnosi','a, b','Ikkala argument ham son yoki ikkalasi ham satr. a+b natijasini asl turida qaytaring.','a+b',[((2,3),5),(('2','3'),'23'),((1.5,2),3.5),(('00','7'),'007')])
one('Datchikda son bormi','Qiymat aniq int yoki float boʻlsa True qaytaring.','type(x) in (int,float)',[(0,True),(0.5,True),(True,False),('1',False)])
one('Boʻsh maydonni toʻldirish','Qiymat None boʻlsa KUTILMOQDA satrini, qolgan holatda qiymatning oʻzini qaytaring.',"'KUTILMOQDA' if x is None else x",[(None,'KUTILMOQDA'),(0,0),('', ''),(False,False)])
add('Ikki qiymatning yorligʻi','a, b','Tur nomlarini bitta / bilan ajrating, avval a turini yozing.','type(a).__name__+"/"+type(b).__name__',[(([],()),'list/tuple'),(({},set()),'dict/set'),((None,False),'NoneType/bool'),((3,'3'),'int/str')])
one('Satr yoki ketma-ketlik','x satr, roʻyxat yoki kortej. x+x natijasini oʻz turida qaytaring.','x+x',[('ab','abab'),([1],[1,1]),((2,),(2,2)),([],[])])
add('Koʻpaytirish tajribasi','x, n','x son yoki satr, n manfiy boʻlmagan butun son. x*n ning tur nomi va natijasini kortejda qaytaring.','(type(x*n).__name__,x*n)',[(('3',2),('str','33')),((3,2),('int',6)),((2.5,2),('float',5.0)),(('A',0),('str',''))])
one('Qiymat qayta tayinlanganda','x — boshlangʻich qiymat. Uni matnli yorliqqa almashtirishdan oldingi va keyingi tur nomlarini kortejda bering.','(type(x).__name__,type("tayyor").__name__)',[(None,('NoneType','str')),(5,('int','str')),('5',('str','str')),([],('list','str'))])
one('Tarkib yoki yagona qiymat','list, tuple, set va dict uchun GURUH, boshqa turlarga BITTA yozing.',"'GURUH' if type(x) in (list,tuple,set,dict) else 'BITTA'",[([], 'GURUH'),('', 'BITTA'),(set(),'GURUH'),(0,'BITTA')])
add('Turini saqlagan nusxa','eski, yangi','eski va yangi bir xil aniq turda boʻlsa yangisini qabul qiling, aks holda eskisini qaytaring.','yangi if type(eski) is type(yangi) else eski',[((2,7),7),(('01',1),'01'),((False,'ha'),False),(([0],[5]),[5])])
add('Tenglikni ikki usulda tekshirish','a, b','(qiymatlar tengmi, aniq turlar tengmi) juftini qaytaring.','(a==b,type(a) is type(b))',[((False,0),(True,False)),((0,'0'),(False,False)),((4,5),(False,True)),(((),()),(True,True))])
one('Dona maydonini tekshirish','Faqat manfiy boʻlmagan aniq int dona sifatida qabul qilinadi. Yaroqli qiymatni, aks holda None qaytaring.','x if type(x) is int and x>=0 else None',[(0,0),(True,None),(-1,None),(12,12)])
add('Yigʻindi ustunining turi','a, b','Ikkala qiymat int yoki float. Ularning yigʻindisi qaysi turda boʻlishini tur nomi bilan qaytaring.','type(a+b).__name__',[((2,3),'int'),((2,3.0),'float'),((0.5,-0.5),'float'),((-7,0),'int')])
one('Import holati xabari','None qiymati uchun YOQ, aniq bool uchun BELGI, son uchun SON, qolganlariga BOSHQA qaytaring.',"'YOQ' if x is None else 'BELGI' if type(x) is bool else 'SON' if type(x) in (int,float) else 'BOSHQA'",[(None,'YOQ'),(False,'BELGI'),(0,'SON'),('0','BOSHQA')])
add('Tovar kartasining sxemasi','kod, dona','Kod satr va dona aniq int boʻlsa True. Kod boʻsh boʻlishi mumkin, dona ishorasi tekshirilmaydi.','type(kod) is str and type(dona) is int',[(('007',0),True),((7,0),False),(('A',True),False),(('',-1),True)])
add('Kiritilgan juftni moslash','a, b','Ikkalasi ham satr yoki ikkalasi ham son (int, float) boʻlsa yigʻindini qaytaring. Boshqa holatda None. bool son sifatida olinmaydi.','a+b if (type(a) is str and type(b) is str) or (type(a) in (int,float) and type(b) in (int,float)) else None',[(('1','2'),'12'),((2,0.5),2.5),((True,1),None),(('1',2),None)])
add('Yozuvda nechta tur bor','a, b, c','Uch qiymat orasidagi turli aniq turlar sonini qaytaring.','len({type(a),type(b),type(c)})',[((0,False,0.0),3),((1,2,3),1),(([],{},[]),2),((None,None,''),2)])
add('Zaxira qiymatlar zanjiri','a, b, c','Birinchi None boʻlmagan qiymatni asl turida qaytaring. Hammasi None boʻlsa None.','a if a is not None else b if b is not None else c',[((None,False,2),False),((0,5,7),0),((None,None,'01'),'01'),((None,None,None),None)])
add('Oʻzgargan maydon sababi','old, new','Turi almashgan boʻlsa TUR, turi saqlanib qiymat oʻzgargan boʻlsa QIYMAT, ikkalasi ham saqlansa BIR XIL yozing.',"'TUR' if type(old) is not type(new) else 'QIYMAT' if old!=new else 'BIR XIL'",[((1,True),'TUR'),((1,1.0),'TUR'),(('01','1'),'QIYMAT'),(([],[]),'BIR XIL')])
add('Davomat kartasi nazorati','ism, ball, keldi','Ism satr, ball aniq int yoki float, keldi aniq bool boʻlsin. Birinchi mos kelmagan maydon nomini (ism, ball, keldi), hammasi mos boʻlsa OK qaytaring.',"'ism' if type(ism) is not str else 'ball' if type(ball) not in (int,float) else 'keldi' if type(keldi) is not bool else 'OK'",[(('Ali',0,False),'OK'),((7,True,0),'ism'),(('Gul',True,1),'ball'),(('Nur',3.5,1),'keldi')])
