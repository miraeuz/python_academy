"""Beginner code-repair labs. Input is provided; students repair the marked construct."""
from html import escape

TASKS = []
def repair(title, prompt, source, edits, cases):
    index = len(TASKS)+1
    source = source.replace('~','\n')+'\n'
    starter = source
    for original, broken in edits:
        assert original in starter
        starter = starter.replace(original,broken,1)
    TASKS.append(dict(id=f'practice30-2.1-k{index:02}',topic='2.1',collection='practice30',
        kind='prog',lv=1+(index-1)//10,title=title,
        prompt=escape(prompt+' Boshlangʻich koddagi xatoni tuzating.'),
        starter=starter,solution=source,files=[],hint=None,
        tests=[dict(stdin='\n'.join(map(str,values))+'\n',expect=output+'\n') for values,output in cases]))

repair('Beyjik printeri','Kiritilgan ismni alohida qatorda chiqaring. Python buyruq nomlarida katta-kichik harfni farqlaydi.',
'ism=input()~print(ism)',[('print','Print')],[(('Ali',),'Ali'),(('Gul',),'Gul'),(('Nur Ali',),'Nur Ali'),(('A',),'A')])
repair('Quti raqami matn sifatida','Kiritilgan quti raqamini boshidagi nollar bilan aynan chiqaring. Oʻzgaruvchi nomini matn bilan adashtirmang.',
'kod=input()~print(kod)',[('print(kod)','print("kod")')],[(('001',),'001'),(('7',),'7'),(('00',),'00'),(('045',),'045')])
repair('Kutib olish oynasi','Avval Salom, keyingi qatorda kiritilgan ism chiqsin. Buyruqlar tartibini tuzating.',
'ism=input()~print("Salom")~print(ism)',[('print("Salom")\nprint(ism)','print(ism)\nprint("Salom")')],[(('Anvar',),'Salom\nAnvar'),(('Gul',),'Salom\nGul'),(('A B',),'Salom\nA B'),(('Z',),'Salom\nZ')])
repair('Yetishmagan yopuvchi qavs','Ikki qatordagi butun sonlar yigʻindisini chiqaring. Oxirgi buyruq qavslarini juftlang.',
'a=int(input())~b=int(input())~print(a+b)',[('print(a+b)','print(a+b')],[((2,3),'5'),((0,0),'0'),((-2,1),'-1'),((9,1),'10')])
repair('Mahsulot va narx satri','Mahsulot nomi va narxi alohida kiritiladi. Ikkalasini bitta boʻshliq bilan bir qatorda chiqaring.',
'nom=input()~narx=input()~print(nom, narx)',[('nom, narx','nom narx')],[(('Non',4),'Non 4'),(('Sut',8),'Sut 8'),(('A B',0),'A B 0'),(('Gul',15),'Gul 15')])
repair('Koʻcha yorligʻi','Birinchi qatorda Koʻcha, ikkinchisida kirishdagi manzil chiqsin. Matnning qoʻshtirnoqlarini juftlang.',
'manzil=input()~print("Koʻcha")~print(manzil)',[('"Koʻcha"','"Koʻcha')],[(('Bogʻ',),'Koʻcha\nBogʻ'),(('A',),'Koʻcha\nA'),(('1',),'Koʻcha\n1'),(('Eski shahar',),'Koʻcha\nEski shahar')])
repair('Asossiz chekinish','Butun son va undan bir katta sonni alohida qatorlarda chiqaring. Bu dasturda blok yoʻq.',
'n=int(input())~print(n)~print(n+1)',[('print(n+1)','    print(n+1)')],[((0,),'0\n1'),((3,),'3\n4'),((-1,),'-1\n0'),((9,),'9\n10')])
repair('Bir xil yozilgan nom','Javon kodi va xona kodi alohida beriladi. Xona kodi, keyin javon kodi chiqsin. Identifikatorning harflarini tekshiring.',
'javon=input()~xona=input()~print(xona, javon)',[('xona, javon','Xona, javon')],[(('J2','A'),'A J2'),(('3','7'),'7 3'),(('AA','Z'),'Z AA'),(('B','B'),'B B')])
repair('Raqamli ifoda','Kiritilgan butun sonning ikki baravarini chiqaring. Ifodani hisoblash uchun ortiqcha qoʻshtirnoqni toping.',
'n=int(input())~print(n+n)',[('print(n+n)','print("n+n")')],[((0,),'0'),((2,),'4'),((-4,),'-8'),((9,),'18')])
repair('Ikki mustaqil buyruq','Ikki matn alohida kiritiladi. Har biri oʻz qatorida chiqsin. Qoʻshilib qolgan buyruqlarni ajrating.',
'a=input()~b=input()~print(a)~print(b)',[('print(a)\nprint(b)','print(a) print(b)')],[(('X','Y'),'X\nY'),(('A B','C'),'A B\nC'),(('0','1'),'0\n1'),(('A','A'),'A\nA')])
repair('Harorat ogohlantirishi','Harorat manfiy boʻlsa MUZ, keyin har qanday holatda TAMOM chiqsin. Blok sarlavhasini tuzating.',
't=int(input())~if t<0:~    print("MUZ")~print("TAMOM")',[('t<0:','t<0')],[((-1,),'MUZ\nTAMOM'),((0,),'TAMOM'),((3,),'TAMOM'),((-9,),'MUZ\nTAMOM')])
repair('Faqat toʻla quti','Miqdor 10 boʻlsa TOLA chiqsin. Oxirida har doim miqdorni chiqaring. Shartdagi tekshiruvni tuzating.',
'n=int(input())~if n==10:~    print("TOLA")~print(n)',[('n==10','n=10')],[((10,),'TOLA\n10'),((9,),'9'),((0,),'0'),((11,),'11')])
repair('Bir blokdagi ikki xabar','Kirish HA boʻlsa KIR va OʻTIR alohida qatorlarda chiqsin. Keyin hamma uchun DARS chiqsin.',
's=input()~if s=="HA":~    print("KIR")~    print("OʻTIR")~print("DARS")',[('    print("OʻTIR")','print("OʻTIR")')],[(('HA',),'KIR\nOʻTIR\nDARS'),(('YOQ',),'DARS'),(('ha',),'DARS'),(('0',),'DARS')])
repair('Kassadan chiqish','Narx musbat boʻlsa avval TOVAR chiqsin. CHEK esa barcha holatda chiqishi kerak. Oxirgi qatorning joyini tekshiring.',
'n=int(input())~if n>0:~    print("TOVAR")~print("CHEK")',[('\nprint("CHEK")','\n    print("CHEK")')],[((1,),'TOVAR\nCHEK'),((0,),'CHEK'),((-1,),'CHEK'),((7,),'TOVAR\nCHEK')])
repair('Lampaning ikki holati','1 kiritilsa YONIQ, boshqa butun sonda OCHIQ EMAS chiqsin. else tegishli if bilan bir ustunda turadi.',
'n=int(input())~if n==1:~    print("YONIQ")~else:~    print("OCHIQ EMAS")',[('else:','    else:')],[((1,),'YONIQ'),((0,),'OCHIQ EMAS'),((-1,),'OCHIQ EMAS'),((2,),'OCHIQ EMAS')])
repair('Yoyilgan smeta','Uch qatordan olingan xarajatlar yigʻindisini chiqaring. Koʻp satrli ifodani qavs ichida yakunlang.',
'a=int(input())~b=int(input())~c=int(input())~jami=(a~      + b~      + c)~print(jami)',[('jami=(a','jami=a')],[((1,2,3),'6'),((0,0,0),'0'),((3,-4,2),'1'),((10,5,1),'16')])
repair('Ikki mustaqil belgi','Birinchi va ikkinchi son alohida tekshiriladi. Musbat boʻlganlar uchun mos ravishda A va B chiqsin. Oxirida OXIRI chiqsin.',
'a=int(input())~b=int(input())~if a>0:~    print("A")~if b>0:~    print("B")~print("OXIRI")',[('\nif b>0:\n    print("B")','\n    if b>0:\n        print("B")')],[((0,1),'B\nOXIRI'),((2,1),'A\nB\nOXIRI'),((0,0),'OXIRI'),((1,0),'A\nOXIRI')])
repair('Avval oʻqish keyin hisoblash','Birinchi sonda kelgan, ikkinchisida ketgan odamlar soni. Farqni chiqaring. Qiymat ishlatilishidan oldin oʻqilgan boʻlsin.',
'keldi=int(input())~ketdi=int(input())~farq=keldi-ketdi~print(farq)',[('ketdi=int(input())\nfarq=keldi-ketdi','farq=keldi-ketdi\nketdi=int(input())')],[((7,2),'5'),((0,0),'0'),((2,3),'-1'),((10,1),'9')])
repair('Chegirma xabari','Narx kamida 100 boʻlsa AKSIYA chiqsin. Keyingi qatorda yoki xabar boʻlmasa yagona qatorda narx chiqsin. Taqqoslash belgilarini toʻgʻri yozing.',
'n=int(input())~if n>=100:~    print("AKSIYA")~print(n)',[('>=','= >')],[((100,),'AKSIYA\n100'),((99,),'99'),((0,),'0'),((101,),'AKSIYA\n101')])
repair('Sahna koʻrsatmasi','S kiritilsa SAHNA, aks holda ZAL chiqsin. Keyin barcha holatda kiritilgan belgini yozing. Ortiqcha chekinishni tuzating.',
's=input()~if s=="S":~    print("SAHNA")~else:~    print("ZAL")~print(s)',[('\nprint(s)','\n    print(s)')],[(('S',),'SAHNA\nS'),(('A',),'ZAL\nA'),(('s',),'ZAL\ns'),(('Z',),'ZAL\nZ')])
repair('Ikki ruxsatli eshik','Karta va PIN holati 0 yoki 1. Karta 1 boʻlsa KARTA, shunda PIN ham 1 boʻlsa KIR chiqsin. Yakunda DOIM chiqsin.',
'a=int(input())~b=int(input())~if a==1:~    print("KARTA")~    if b==1:~        print("KIR")~print("DOIM")',[('    if b==1:\n        print("KIR")','if b==1:\n    print("KIR")'),('\nprint("DOIM")','\n    print("DOIM")')],[((0,1),'DOIM'),((1,0),'KARTA\nDOIM'),((1,1),'KARTA\nKIR\nDOIM'),((0,0),'DOIM')])
repair('Qaysi shartga tegishli','Birinchi son 0 boʻlsa DAM chiqsin. Aks holda ikkinchi son musbat boʻlsa BAND, boshqa holatda BOSH chiqsin. else bloklarini moslashtiring.',
'a=int(input())~b=int(input())~if a==0:~    print("DAM")~else:~    if b>0:~        print("BAND")~    else:~        print("BOSH")',[('    else:\n        print("BOSH")','else:\n    print("BOSH")')],[((0,1),'DAM'),((1,0),'BOSH'),((1,2),'BAND'),((0,-1),'DAM')])
repair('Kassa narxini yangilash','Boshlangʻich narx va ustama beriladi. Dastlab eski narx, soʻng ustama qoʻshilgan narx chiqsin. Registr va buyruqlar tartibini tuzating.',
'n=int(input())~k=int(input())~print(n)~n=n+k~print(n)',[('print(n)\nn=n+k','n=N+k\nprint(n)')],[((5,2),'5\n7'),((0,0),'0\n0'),((8,-1),'8\n7'),((2,5),'2\n7')])
repair('Hisobotning uch holati','Qoldiq manfiy boʻlsa QARZ, nol boʻlsa TENG, musbat boʻlsa ORTIQ chiqsin. Oxirida barcha holatda qoldiq chiqsin.',
'n=int(input())~if n<0:~    print("QARZ")~elif n==0:~    print("TENG")~else:~    print("ORTIQ")~print(n)',[('elif n==0:','elif n==0'),('\nprint(n)','\n    print(n)')],[((-4,),'QARZ\n-4'),((0,),'TENG\n0'),((5,),'ORTIQ\n5'),((-1,),'QARZ\n-1')])
repair('Sinov protokolining chegarasi','Ball kamida 60 boʻlsa OTDI chiqsin. Faqat oʻtganlardan 90 yoki yuqori olganga FAXR ham chiqsin. Ball oxirida barcha uchun yozilsin.',
'n=int(input())~if n>=60:~    print("OTDI")~    if n>=90:~        print("FAXR")~print(n)',[('        print("FAXR")','    print("FAXR")'),('\nprint(n)','\n        print(n)')],[((59,),'59'),((60,),'OTDI\n60'),((89,),'OTDI\n89'),((90,),'OTDI\nFAXR\n90')])
repair('Bir xil harfli ikki belgi','a va A turli nomlar. Ikki matnni shu tartibda oʻqing. Birinchi qatorda ikkinchi matn, keyin ikkala matn dastlabki tartibda bitta boʻshliq bilan chiqsin.',
'a=input()~A=input()~print(A)~print(a, A)',[('A=input()','a=input()'),('print(a, A)','print(a A)')],[(('X','Y'),'Y\nX Y'),(('x','X'),'X\nx X'),(('0','00'),'00\n0 00'),(('AB','Z'),'Z\nAB Z')])
repair('Yoʻl xarajati qaydi','Ikki xarajatni qoʻshib ikki baravar qiling. Qiymat 20 dan oshsa LIMIT yozilsin. Yakunda har doim qiymat chiqsin. Koʻp qatorli ifoda va blokni tuzating.',
'a=int(input())~b=int(input())~jami=(a~      +b)*2~if jami>20:~    print("LIMIT")~print(jami)',[('+b)*2','+b*2'),('\nprint(jami)','\n    print(jami)')],[((5,5),'20'),((6,5),'LIMIT\n22'),((0,0),'0'),((1,2),'6')])
repair('Sport zaliga kelish','Avval ism chiqsin. Aʼzolik belgisi HA boʻlsa AZO, qolganlarga MEHMON chiqsin. Oxirida zal raqamini chiqaring.',
'ism=input()~belgi=input()~zal=input()~print(ism)~if belgi=="HA":~    print("AZO")~else:~    print("MEHMON")~print(zal)',[('print(ism)','print("ism")'),('else:','else'),('\nprint(zal)','\n    print(zal)')],[(('A','HA',1),'A\nAZO\n1'),(('B','Y',2),'B\nMEHMON\n2'),(('Z','ha',3),'Z\nMEHMON\n3'),(('Ali','HA',5),'Ali\nAZO\n5')])
repair('Ustaxona hisob varagʻi','Jami narx dona × narx. Dona nol boʻlsa BOSH, aks holda jami narx chiqsin. Har ikki holatda yakuniy qator YOPILDI boʻlsin.',
'dona=int(input())~narx=int(input())~jami=dona*narx~if dona==0:~    print("BOSH")~else:~    print(jami)~print("YOPILDI")',[('dona*narx','dona*Narx'),('    print(jami)','print(jami)'),('print("YOPILDI")','    print("YOPILDI")')],[((0,5),'BOSH\nYOPILDI'),((2,3),'6\nYOPILDI'),((3,0),'0\nYOPILDI'),((1,9),'9\nYOPILDI')])
repair('Yetkazish yakuniy bileti','Birinchi qatorda manzil. Yuk musbat boʻlsa YUK, yuk 10 dan katta boʻlsa yana OGIR chiqsin. Oxirida har doim TAMOM chiqsin.',
'manzil=input()~yuk=int(input())~print(manzil)~if yuk>0:~    print("YUK")~    if yuk>10:~        print("OGIR")~print("TAMOM")',[('print(manzil)','Print(manzil)'),('    if yuk>10:','    if yuk>10'),('\nprint("TAMOM")','\n        print("TAMOM")')],[(('A',0),'A\nTAMOM'),(('B',1),'B\nYUK\nTAMOM'),(('C',10),'C\nYUK\nTAMOM'),(('D',11),'D\nYUK\nOGIR\nTAMOM')])
