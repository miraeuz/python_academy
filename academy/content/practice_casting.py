"""2.8: hand-calculated examples test conversion values and exact return types."""
from html import escape
from textwrap import indent
TASKS = []

def lab(title, args, goal, body, cases):
    sig = f'def yechim({args}):'
    i = len(TASKS)+1
    tests = []
    for values, answer in cases:
        call = 'yechim('+', '.join(map(repr,values))+')'
        tests.append(dict(call=call,expect=repr(answer)))
    # The fourth example also checks exact type: numeric equality alone
    # cannot distinguish an int answer from a numerically equal float.
    last = tests[-1]
    tests.append(dict(call='type('+last['call']+').__name__',expect=repr(type(cases[-1][1]).__name__)))
    TASKS.append(dict(id=f'practice30-2.8-c{i:02}',topic='2.8',kind='func',name='yechim',
        collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(goal)+' <code>'+escape(sig[4:-1])+'</code>.',
        starter=sig+'\n    pass\n',solution=sig+'\n'+indent(body.replace('~','\n'),'    ')+'\n',
        tests=tests,files=[],hint=None))

def one(title,goal,expr,cases):
    lab(title,'x',goal,'return '+expr,[((x,),y) for x,y in cases])

one('Sanagich matnini oʻqish','Butun son yozilgan matnni int qiymatiga aylantiring.','int(x)',[('007',7),('-3',-3),('0',0),(' +12 ',12)])
one('Tarozidagi kasr','Nuqta bilan yozilgan massa matnini float qiymatida qaytaring.','float(x)',[('3.5',3.5),('0',0.0),('7.00',7.0),(' .25 ',0.25)])
one('Termometrning butun qismi','Harorat float sifatida beriladi. Kasr qismini tashlab int qaytaring.','int(x)',[(3.9,3),(-3.9,-3),(-0.8,0),(5.0,5)])
one('Matnli inventar raqami','Butun inventar raqamini satrga aylantiring.','str(x)',[(0,'0'),(-2,'-2'),(120,'120'),(7,'7')])
one('Raqamli signal holati','Butun sonli signalni bool qiymatiga aylantiring.','bool(x)',[(0,False),(1,True),(-2,True),(8,True)])
one('Toʻldirilgan matn maydoni','Matn kamida bitta belgi saqlasa True qaytaring. Boʻshliq ham belgi.','bool(x)',[('',False),('0',True),(' ',True),('False',True)])
one('Davomat belgisi raqamda','Mantiqiy qatnashish belgisini 0 yoki 1 butun soniga aylantiring.','int(x)',[(False,0),(True,1)])
one('Navbatdagi tartib raqami','Joriy raqam butun son matni. Keyingi raqamni int sifatida qaytaring.','int(x)+1',[('09',10),('0',1),('-1',0),(' 20 ',21)])
one('Sanoqni haqiqiy songa oʻtkazish','Butun dona sonini float qilib qaytaring.','float(x)',[(0,0.0),(1,1.0),(25,25.0),(99,99.0)])
one('Peshtaxta kodi uchun prefiks','Butun raqam oldiga T- qoʻshib satr qaytaring.','"T-"+str(x)',[(0,'T-0'),(8,'T-8'),(12,'T-12'),(105,'T-105')])
lab('Ikki terminal tushumi','a, b','Ikkita butun son matnidagi tushumlarni son sifatida qoʻshib int qaytaring.','return int(a)+int(b)',[(('2','3'),5),(('00','7'),7),(('-4','4'),0),(('12','-2'),10)])
one('Kasr yozuvidan butun daraja','Nuqtali son matnini avval float, keyin int ga aylantiring.','int(float(x))',[('3.99',3),('-3.99',-3),('-.2',0),('12.0',12)])
one('Signal ikki bosqichda','Butun son yozilgan matnni avval son, keyin bool ga aylantiring.','bool(int(x))',[('0',False),('00',False),('-1',True),(' +2 ',True)])
one('Butun yozuvni ixchamlashtirish','Butun son matnidan ortiqcha nol, boʻshliq va musbat ishorani olib tashlab, standart oʻnlik satrni qaytaring.','str(int(x))',[('000','0'),(' +007 ','7'),('-012','-12'),('-0','0')])
one('Juftga yaxlitlash taymeri','Float qiymatni round(x) bilan eng yaqin butun songa yaxlitlang. Teng masofada juft son tanlanadi.','round(x)',[(2.5,2),(3.5,4),(-2.5,-2),(-3.5,-4)])
one('Aniqligi bir xonali oʻlchov','Son matnini float ga aylantirib, round bilan bir kasr xonasigacha yaxlitlangan float qaytaring.','round(float(x),1)',[('1.25',1.2),('1.75',1.8),('-2.25',-2.2),('3',3.0)])
lab('Yuk haqining koʻpaytmasi','massa, tarif','Massa kasrli matn, tarif butun son matni. Umumiy haqni float sifatida qaytaring.','return float(massa)*int(tarif)',[(('2.5','4'),10.0),(('0','12'),0.0),(('.25','8'),2.0),(('3','02'),6.0)])
lab('Haroratdagi siljish','old, yangi','Ikkita kasrli harorat matni berilgan. Yangi haroratdan eskisini ayirib float qaytaring.','return float(yangi)-float(old)',[(('-2.5','1'),3.5),(('0','0.0'),0.0),(('4','1.5'),-2.5),(('-3','-4'),-1.0)])
one('Raqamli qavat koʻrsatkichi','Kasrli son matnidan nol tomonga kesilgan butun qismni oling va satr qilib qaytaring.','str(int(float(x)))',[('-0.9','0'),('-2.8','-2'),('4.7','4'),('07.0','7')])
lab('Ustunlar qoʻshiladimi','a, b','Ikki butun son matnini avval yonma-yon yozing, keyin alohida songa aylantirib qoʻshing. (birlashtirilgan satr, yigʻindi) juftini qaytaring.','return a+b,int(a)+int(b)',[(('2','3'),('23',5)),(('00','7'),('007',7)),(('0','0'),('00',0)),(('12','1'),('121',13))])
lab('Kvitansiyaning turi saqlansin','kod, narx, dona','Kod matnini aynan saqlang. Narx va dona butun son matnlari. (kod, jami narx) kortejini qaytaring.','return kod,int(narx)*int(dona)',[(('007','4','2'),('007',8)),(('00','15','0'),('00',0)),(('A','0','5'),('A',0)),(('09','8','3'),('09',24))])
lab('Baholar oʻrtachasi matndan','a, b, c','Uch baho butun son matnlarida. Oʻrtachani ikki kasr xonasigacha yaxlitlangan float sifatida qaytaring.','return round((int(a)+int(b)+int(c))/3,2)',[(('4','5','5'),4.67),(('0','0','0'),0.0),(('3','3','4'),3.33),(('5','4','3'),4.0)])
lab('Yaxlitlashdagi tafovut','x','Kasrli matndan (int bilan kesilgan qiymat, round bilan yaxlitlangan qiymat) juftini qaytaring.','n=float(x)~return int(n),round(n)',[(('-3.75',),(-3,-4)),(('2.5',),(2,2)),(('3.5',),(3,4)),(('-0.25',),(0,0))])
lab('Ombordagi yozuvlar tengligi','a, b','Butun son matnlari uchun (matnlar aynan tengmi, sonlar tengmi) juftini qaytaring.','return a==b,int(a)==int(b)',[(('02','2'),(False,True)),(('0','0'),(True,True)),(('-0','+0'),(False,True)),(('3','4'),(False,False))])
lab('Oʻnlikdagi xato qanday ataladi','x','int(x) ishlasa butun sonni, ValueError yuz bersa FORMAT satrini qaytaring. x har doim satr. Tayyor try/except andozasidan foydalaning.','try:~    return int(x)~except ValueError:~    return "FORMAT"',[(('5.0',),'FORMAT'),((' +5 ',),5),(('',),'FORMAT'),(('09',),9)])
lab('Yoʻq oʻlchov yoki nol','x','Boʻsh satr qiymat yoʻqligini bildiradi va None qaytsin. Boshqa kirishlar toʻgʻri son matni. Ularni float qiymatida qaytaring.','return None if x=="" else float(x)',[(('',),None),(('0',),0.0),(('-2.5',),-2.5),(('00',),0.0)])
lab('Ikki bosqichli vaqt hisobi','soat, minut','Butun soat va kasrli daqiqalar matnda berilgan. Jami sekundni hisoblang, faqat oxirida int bilan kasr qismini olib tashlang.','return int(int(soat)*3600+float(minut)*60)',[(('1','0.5'),3630),(('0','1.125'),67),(('02','0'),7200),(('0','0.25'),15)])
lab('Foizli davomat hisoboti','keldi, jami','Keldi va jami butun son matnlari. Jami musbat. Kelganlar foizini eng yaqin butunga round bilan yaxlitlab, oxiriga % qoʻshilgan satr qaytaring.','return str(round(100*int(keldi)/int(jami)))+"%"',[(('1','8'),'12%'),(('3','8'),'38%'),(('0','15'),'0%'),(('07','7'),'100%')])
lab('Faqat oxirida yaxlitlash','a, b','Ikki kasrli matnni songa aylantiring. (alohida yaxlitlangan sonlar yigʻindisi, yigʻindini yaxlitlash natijasi) juftini qaytaring. round parametrsiz ishlatilsin.','x,y=float(a),float(b)~return round(x)+round(y),round(x+y)',[(('0.5','0.5'),(0,1)),(('1.5','1.5'),(4,3)),(('-0.5','1.5'),(2,1)),(('2','3'),(5,5))])
lab('Kirish panelining uch holati','x','x boʻsh satr boʻlsa KIRITILMAGAN qaytaring. Boshqa kirishlar butun son matni. Son nol boʻlsa OCHIQ EMAS, boshqa sonlarda FAOL qaytaring.','if x=="":~    return "KIRITILMAGAN"~return "FAOL" if bool(int(x)) else "OCHIQ EMAS"',[(('',),'KIRITILMAGAN'),(('00',),'OCHIQ EMAS'),(('-1',),'FAOL'),((' +0 ',),'OCHIQ EMAS')])
TASKS[24]['starter']='def yechim(x):\n    try:\n        pass\n    except ValueError:\n        pass\n'
TASKS[6]['tests'].extend([
    dict(call='type(yechim(False)).__name__',expect="'int'"),
    dict(call='(yechim(False), yechim(True))',expect='(0, 1)'),
])
