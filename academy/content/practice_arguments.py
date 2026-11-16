"""5.2: positional arguments, return contracts, composition and list side effects."""
from html import escape
from textwrap import indent
TASKS = []
def lab(title,args,goal,body,cases,*,helper='',observe=False):
    n=len(TASKS)+1
    signature=f'def yechim({args}):'
    tests=[]
    for values,result in cases:
        call='yechim('+', '.join(map(repr,values))+')'
        if observe:
            tail=''.join(', '+repr(v) for v in values[1:])
            call=f'(lambda a: (yechim(a{tail}), a))({values[0]!r})'
            result=(None,result)
        tests.append(dict(call=call,expect=repr(result)))
    prefix=helper+'\n\n' if helper else ''
    TASKS.append(dict(id=f'practice30-5.2-a{n:02}',topic='5.2',kind='func',name='yechim',
        collection='practice30',lv=1+(n-1)//10,title=title,prompt=escape(goal)+' <code>'+escape(signature[4:-1])+'</code>.',
        starter=prefix+signature+'\n    pass\n',solution=prefix+signature+'\n'+indent(body.replace('~','\n'),'    ')+'\n',tests=tests,files=[],hint=None))

lab('Joʻnatuvchidan oluvchiga','kimdan, kimga','Ikki ismni berilish tartibida oralariga " -> " qoʻyib qaytaring.','return kimdan+" -> "+kimga',[(('Ali','Gul'),'Ali -> Gul'),(('Gul','Ali'),'Gul -> Ali'),(('A','A'),'A -> A'),(('X','Y'),'X -> Y')])
lab('Ikki bekat orasidagi oʻzgarish','bosh, oxir','Oxirgi koordinatadan boshlangʻich koordinatani ayiring.','return oxir-bosh',[((2,9),7),((9,2),-7),((0,0),0),((-3,1),4)])
lab('Buyurtma donasiga haq','dona, narx','Dona soni va birlik narxidan buyurtma summasini qaytaring.','return dona*narx',[((2,9),18),((0,8),0),((3,0),0),((1,14),14)])
lab('Ikki harfni teskari joylash','bir, ikki','Belgilarni (ikkinchi,birinchi) kortejida qaytaring.','return ikki,bir',[(('A','B'),('B','A')),(('B','A'),('A','B')),(('X','X'),('X','X')),(('0','7'),('7','0'))])
lab('Kerakli nusxalar','yozuv, n','Yozuv n marta yonma-yon takrorlangan satrni qaytaring. n manfiy emas.','return yozuv*n',[(('IT',2),'ITIT'),(('A',0),''),(('',3),''),(('0',3),'000')])
lab('Kassa uchun qaytim','narx, berildi','Berilgan puldan narxni ayiring. Yetishmagan summa manfiy chiqsin.','return berildi-narx',[((8,10),2),((10,8),-2),((4,4),0),((0,3),3)])
lab('Chegaraga yetgan dars','bajarildi, reja','Bajarilgan darslar soni rejaga yetgan yoki oshganini bool shaklida qaytaring.','return bajarildi>=reja',[((4,5),False),((5,5),True),((6,3),True),((0,1),False)])
lab('Navbat boshidagi ism','ismlar','Roʻyxat boʻsh boʻlsa None, aks holda birinchi ism qaytsin.','return ismlar[0] if ismlar else None',[(([],),None),((['Ali'],),'Ali'),((['Gul','Ali'],),'Gul'),(([''],),'')])
lab('Uch ustunli katalog kaliti','bino, xona, joy','Uchta satrni shu tartibda nuqta bilan ajratilgan katalog kalitiga aylantiring.','return ".".join((bino,xona,joy))',[(('A','02','7'),'A.02.7'),(('B','7','02'),'B.7.02'),(('1','1','1'),'1.1.1'),(('C','0','00'),'C.0.00')])
lab('Ikki javonning chegaralari','a, b','Avval kichik, keyin katta qiymatni kortejda bering.','return min(a,b),max(a,b)',[((3,7),(3,7)),((8,2),(2,8)),((0,0),(0,0)),((-1,-4),(-4,-1))])
lab('Paket soni va ortgani','dona, paket','Paket sigʻimi musbat. (toʻliq paketlar, ortgan dona) ni qaytaring.','return divmod(dona,paket)',[((17,5),(3,2)),((4,7),(0,4)),((0,8),(0,0)),((9,3),(3,0))])
lab('Mashgʻulot natijalari jufti','ballar','(jami ball, baholar soni) ni qaytaring. Boʻsh roʻyxat ham mumkin.','return sum(ballar),len(ballar)',[(([],),(0,0)),(([0],),(0,1)),(([4,5],),(9,2)),(([3,3,3],),(9,3))])
lab('Sinov minimumi va yoyilishi','v','Boʻsh roʻyxat uchun None. Aks holda (minimum, maksimum minus minimum) qaytsin.','return (min(v),max(v)-min(v)) if v else None',[(([],),None),(([-2,3],),(-2,5)),(([7],),(7,0)),(([2,2],),(2,0))])
lab('Narx va chegirmaning ikki natijasi','narx, chegirma','Chegirma butun summa va narxdan oshmaydi. (toʻlanadigan summa, tejalgan summa) ni qaytaring.','return narx-chegirma,chegirma',[((100,25),(75,25)),((5,5),(0,5)),((7,0),(7,0)),((0,0),(0,0))])
lab('Jurnalga ishtirokchi qoʻshish','ismlar, ism','Ismni aynan berilgan roʻyxat oxiriga qoʻshing. Funksiya None qaytarsin.','ismlar.append(ism)',[(([],'Ali'),['Ali']),((['A'],'B'),['A','B']),((['X'],'X'),['X','X']),((['Z'],''),['Z',''])],observe=True)
lab('Yozuvni yangi nusxaga qoʻshish','ismlar, ism','Ism oxiriga qoʻshilgan yangi roʻyxat va asl roʻyxatni (yangi,asl) koʻrinishida qaytaring. Asl mazmun saqlansin.','return ismlar+[ism],ismlar',[(([],'A'),(['A'],[])),((['X'],'X'),(['X','X'],['X'])),((['Z'],'B'),(['Z','B'],['Z'])),((['1'],'0'),(['1','0'],['1']))])
lab('Talabni ikki yoʻnalishda hisoblash','a, b','Berilgan farq(x,y) yordamida avval a dan b gacha, keyin b dan a gacha ishorali oʻzgarishni qaytaring.','return farq(a,b),farq(b,a)',[((2,8),(6,-6)),((0,0),(0,0)),((-1,1),(2,-2)),((5,3),(-2,2))],helper='def farq(x,y):\n    return y-x')
lab('Birinchi va oxirgi masofa','x, y','Berilgan kvadrat yordamida (0,0) dan (x,y) gacha masofa kvadratini qaytaring.','return kvadrat(x)+kvadrat(y)',[((3,4),25),((0,0),0),((-2,3),13),((5,0),25)],helper='def kvadrat(n):\n    return n*n')
lab('Bir xil kodni qayta kiritmaslik','kodlar, kod','Kod yoʻq boʻlsa roʻyxat oxiriga qoʻshing. Mavjud boʻlsa tartib saqlansin. None qaytarsin.','if kod not in kodlar:~    kodlar.append(kod)',[(([],'A'),['A']),((['B','A'],'B'),['B','A']),((['A'],'a'),['A','a']),((['X','X'],'X'),['X','X'])],observe=True)
lab('Toʻlov qismlarini ajratish','tolov, qarz','Ikkalasi manfiy emas. Toʻlov avval qarzga ketadi. (qarzga ketgan qism, ortgan pul) qaytsin.','qoplandi=min(tolov,qarz)~return qoplandi,tolov-qoplandi',[((8,5),(5,3)),((5,8),(5,0)),((0,2),(0,0)),((7,0),(0,7))])
lab('Ikki mahsulotning yagona cheki','a, na, b, nb','a va b birlik narxlari, na va nb miqdorlar. Berilgan summa funksiyasini ikki marta chaqirib (birinchi summa,ikkinchi summa,jami) ni qaytaring.','bir=summa(a,na)~ikki=summa(b,nb)~return bir,ikki,bir+ikki',[((2,3,4,5),(6,20,26)),((0,8,2,1),(0,2,2)),((9,0,1,0),(0,0,0)),((4,1,3,2),(4,6,10))],helper='def summa(narx,dona):\n    return narx*dona')
lab('Joyni faqat haqiqiy indeksda yangilash','joylar, i, nom','Indeks 0 dan boshlanadi. Mavjud oʻringa nom yozing. Manfiy yoki chegaradan tashqari indeksda roʻyxat saqlansin. None qaytarsin.','if 0<=i<len(joylar):~    joylar[i]=nom',[((['A','B'],1,'X'),['A','X']),((['A'],-1,'X'),['A']),(([],0,'X'),[]),((['Z'],1,'A'),['Z'])],observe=True)
lab('Barcha qayta olingan ballar','ballar, chegara','Chegaradan kichik har bir ballni chegara bilan almashtiring. Oʻsha roʻyxatni yangilang va None qaytaring.','for i in range(len(ballar)):~    if ballar[i]<chegara:~        ballar[i]=chegara',[(([2,8,3],5),[5,8,5]),(([],3),[]),(([0],0),[0]),(([-5,-1],-2),[-2,-1])],observe=True)
lab('Ikki urinishdan yaxshi baho','bir, ikki','Baholar son yoki None. Ikkalasi mavjud boʻlsa kattasini, bittasi boʻlsa oʻshani, hech biri boʻlmasa None qaytaring.','if bir is None: return ikki~if ikki is None: return bir~return max(bir,ikki)',[((None,None),None),((0,None),0),((None,4),4),((5,3),5),((2,7),7)])
lab('Oʻlchovlarning ikki guruhi','v, chegara','Roʻyxat tartibini saqlab, (chegaradan past qiymatlar roʻyxati, qolganlari roʻyxati) juftini qaytaring.','return [x for x in v if x<chegara],[x for x in v if x>=chegara]',[(([3,1,3,0],3),([1,0],[3,3])),(([],0),([],[])),(([-1],0),([-1],[])),(([0,1],0),([],[0,1]))])
lab('Kesma oxirlarini tenglashtirish','v','Ikki yoki koʻp son boʻlsa birinchi va oxirgi qiymat oʻrniga ularning eski yigʻindisini yozing. Oʻrtadagi elementlar saqlansin. Qisqa roʻyxatga tegmang. None qaytarsin.','if len(v)>=2:~    jami=v[0]+v[-1]~    v[0]=v[-1]=jami',[(([2,8,5],),[7,8,7]),(([1,2],),[3,3]),(([4],),[4]),(([],),[])],observe=True)
lab('Hisobdan oʻtgan qatnashchilar','ballar, chegara','(oʻtganlar soni, oʻtmaganlar soni, eng yuqori ball) ni qaytaring. Chegaraga teng ball oʻtadi. Boʻsh roʻyxatda eng yuqori ball None.','otdi=sum(x>=chegara for x in ballar)~return otdi,len(ballar)-otdi,max(ballar,default=None)',[(([],4),(0,0,None)),(([3,4,5],4),(2,1,5)),(([0],1),(0,1,0)),(([7,7],7),(2,0,7))])
lab('Hisoblangan vaqtni boʻlib qaytarish','boshlanish, davom','Boshlanish yarim tundan oʻtgan daqiqa (0..1439), davom manfiy boʻlmagan daqiqa. (oʻtgan kunlar, yakuniy soat, yakuniy daqiqa) ni qaytaring.','kun,daq=divmod(boshlanish+davom,1440)~soat,minut=divmod(daq,60)~return kun,soat,minut',[((1430,20),(1,0,10)),((0,0),(0,0,0)),((60,2880),(2,1,0)),((125,5),(0,2,10))])
lab('Qoʻshni punktlar xarajati','punktlar','Son oʻqidagi punktlarga ketma-ket boring. qadam(a,b) yordamida (jami yoʻl, eng uzun qadam) qaytaring. Ikki punkt yetishmasa ikkala natija 0.','jami=eng=0~for i in range(1,len(punktlar)):~    d=qadam(punktlar[i-1],punktlar[i])~    jami+=d~    eng=max(eng,d)~return jami,eng',[(([0,4,1],),(7,4)),(([],),(0,0)),(([3],),(0,0)),(([-2,2,2,5],),(7,4))],helper='def qadam(a,b):\n    return abs(b-a)')
lab('Kirimlarni omborga joylash','qoldiq, kirim','Ikki roʻyxat bir xil uzunlikda. Har pozitsiyadagi kirimni mos qoldiqqa qoʻshing. Oʻzgarish chaqiruvchining qoldiq roʻyxatida saqlansin. Funksiya None qaytarsin.','for i in range(len(qoldiq)):~    qoldiq[i]+=kirim[i]',[(( [5,0],[2,3]),[7,3]),(([],[]),[]),(([0],[0]),[0]),(([1,4,2],[0,1,5]),[1,5,7])],observe=True)
