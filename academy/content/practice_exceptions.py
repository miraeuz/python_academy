"""14.7. Hand-authored input/output pairs, independent of reference implementations."""
from html import escape
from textwrap import indent

TASKS = []

def task(title, args, prompt, body, cases):
    number = len(TASKS) + 1
    signature = f"def yechim({args}):"
    TASKS.append(dict(
        id=f'practice30-14.7-f{number:02}', topic='14.7', kind='func', name='yechim',
        collection='practice30', lv=1+(number-1)//10, title=title,
        prompt=f'<code>yechim({args})</code>. '+escape(prompt),
        starter=signature+'\n    pass\n', solution=signature+'\n'+indent(body.replace('~','\n'),'    '),
        tests=[dict(call='yechim('+', '.join(map(repr, values))+')', expect=repr(result))
               for values,result in cases], hint=None, files=[]))

task('Hisoblagich yozuvi','s','Satrni int bilan oʻqing. Oʻqilmasa None qaytaring.',
     'try: return int(s)~except ValueError: return None',[((' 12 ',),12),(('x',),None),(('-5',),-5),(('1.2',),None)])
task('Navbatdagi bemor','a','Roʻyxatdagi birinchi ismni qaytaring. Navbat boʻsh boʻlsa NAVBAT BOSH yozing.',
     "try: return a[0]~except IndexError: return 'NAVBAT BOSH'",[((['Ali'],),'Ali'),(([],),'NAVBAT BOSH'),((['Gul','Dil'],),'Gul'),(([''],),'')])
task('Ombor kodi','d, kod','Lugʻatdan kodning zaxirasini qaytaring. Kod yoʻq boʻlsa -1. Zaxiralar manfiy emas.',
     'try: return d[kod]~except KeyError: return -1',[(({'A':0},'A'),0),(({},'B'),-1),(({'A':8},'A'),8),(({'A':1},'a'),-1)])
task('Guruhga taqsimlash','n, k','n dona daftarni k guruhga teng tarqating. Har guruhga tushgan butun ulushni qaytaring. k nol boʻlsa None. Ikkala son manfiy emas.',
     'try: return n//k~except ZeroDivisionError: return None',[((17,5),3),((8,0),None),((0,3),0),((7,1),7)])
task('Chiptadagi oy','s','Oy raqami yozilgan satrni int bilan oʻqing. 1..12 boʻlsa raqamni, qolgan holatda 0 qaytaring.',
     'try: n=int(s)~except ValueError: return 0~return n if 1<=n<=12 else 0',[(('12',),12),(('13',),0),(('iyun',),0),(('01',),1)])
task('Qidirilgan bekat','a, nom','Bekat nomlari roʻyxatida nomning birinchi indeksini qaytaring. Topilmasa -1.',
     'try: return a.index(nom)~except ValueError: return -1',[((['A','B','A'],'A'),0),(([],'A'),-1),((['A','B'],'B'),1),((['X'],'x'),-1)])
task('Kurs uchun yosh','s','Satr butun songa oʻqilmasa FORMAT, 16 dan kichik boʻlsa ERTA, aks holda QABUL qaytaring.',
     "try: n=int(s)~except ValueError: return 'FORMAT'~return 'ERTA' if n<16 else 'QABUL'",[(('15',),'ERTA'),(('16',),'QABUL'),(('',),'FORMAT'),(('20',),'QABUL')])
task('Boʻsh qutining maksimumi','a','Sonlar roʻyxatidagi eng katta qiymatni qaytaring. Roʻyxat boʻsh boʻlsa None.',
     'try: return max(a)~except ValueError: return None',[(([],),None),(([-3,-8],),-3),(([0],),0),(([2,9,1],),9)])
task('Juft koordinata','s','Satr vergul bilan ajratilgan aynan ikkita butun sondan iborat boʻlsa [x,y] qaytaring. Aks holda None.',
     "try: x,y=map(int,s.split(','))~except ValueError: return None~return [x,y]",[(('1,-2',),[1,-2]),(('1',),None),(('3,x',),None),(('1,2,3',),None)])
task('Oʻn oltilik bayt','s','int(s,16) yordamida sonni oʻqing. Natija 0..255 boʻlsa uni qaytaring. Boshqa holatda -1.',
     'try: n=int(s,16)~except ValueError: return -1~return n if 0<=n<=255 else -1',[(('FF',),255),(('00',),0),(('100',),-1),(('GG',),-1)])
task('Nosoz datchik satrlari','a','Satrlar roʻyxatidagi butun songa oʻqiladigan qiymatlarni qoʻshing. [yigʻindi, oʻqilmaganlar soni] qaytaring.',
     'total=bad=0~for s in a:~    try: total+=int(s)~    except ValueError: bad+=1~return [total,bad]',[((['3','x','-1'],),[2,1]),(([],),[0,0]),((['x',''],),[0,2]),((['0','4'],),[4,0])])
task('Qavat tugmasi','a, s','Qavat nomini a roʻyxatidan 1 asosli tartib raqami orqali oling. s butun son boʻlmasa FORMAT, qavat mavjud boʻlmasa CHEGARA qaytaring.',
     "try: k=int(s)~except ValueError: return 'FORMAT'~return a[k-1] if 1<=k<=len(a) else 'CHEGARA'",[((['A','B'],'2'),'B'),((['A'],'0'),'CHEGARA'),(([],'1'),'CHEGARA'),((['A'],'?'),'FORMAT')])
task('Nisbat satri','s','a/b shaklidagi satrda ikkita butun son boʻlishi kerak. Format xatosida FORMAT, maxraj nol boʻlsa NOL, aks holda a//b qaytaring.',
     "try: a,b=map(int,s.split('/')); return a//b~except ValueError: return 'FORMAT'~except ZeroDivisionError: return 'NOL'",[(('-3/2',),-2),(('0/0',),'NOL'),(('3/x',),'FORMAT'),(('5/1/1',),'FORMAT')])
task('Birinchi ishlagan urinish','a','Satrlarni tartib bilan int orqali oʻqing. Birinchi muvaffaqiyatli urinish uchun [1 asosli urinish raqami, qiymat] qaytaring. Topilmasa None.',
     'for i,s in enumerate(a,1):~    try: return [i,int(s)]~    except ValueError: continue~return None',[((['?','0','7'],),[2,0]),(([],),None),((['4'],),[1,4]),((['x','y'],),None)])
task('Imtihon protokoli','a','Har bir satr 0..100 oraliqdagi butun ball boʻlishi kerak. Birinchi yaroqsiz satrning 1 asosli raqamini, hammasi toʻgʻri boʻlsa 0 qaytaring.',
     'for i,s in enumerate(a,1):~    try: n=int(s)~    except ValueError: return i~    if not 0<=n<=100: return i~return 0',[((['0','100'],),0),((['2','101'],),2),((['?'],),1),((['8','7','-1'],),3)])
task('Mahsulot kartasi','d, k','d lugʻatida mahsulot kodiga maydonlar lugʻati mos keladi. Mahsulot yoʻq boʻlsa KOD, narx maydoni yoʻq boʻlsa NARX, mavjud boʻlsa uning qiymatini qaytaring.',
     "try: row=d[k]~except KeyError: return 'KOD'~try: return row['narx']~except KeyError: return 'NARX'",[(({},'A'),'KOD'),(({'A':{}},'A'),'NARX'),(({'A':{'narx':0}},'A'),0),(({'B':{'narx':9}},'B'),9)])
task('Kvitansiyadagi vaqt','s','Ikki maydonni ikki nuqta bilan ajrating. Ikkisi ham int orqali oʻqilsin. Soat 0..23, daqiqa 0..59 boʻlsa yarim tundan oʻtgan daqiqani, aks holda -1 qaytaring.',
     "try: h,m=map(int,s.split(':'))~except ValueError: return -1~return 60*h+m if 0<=h<24 and 0<=m<60 else -1",[(('23:59',),1439),(('24:00',),-1),(('2:x',),-1),(('0:0',),0)])
task('Arxivdagi oxirgi oʻlchov','a','Oxiridan boshlab int orqali oʻqiladigan birinchi satrni toping. Natija qiymat boʻlsin. Hech biri oʻqilmasa None.',
     'for s in reversed(a):~    try: return int(s)~    except ValueError: continue~return None',[((['8','9','x'],),9),(([],),None),((['0','?'],),0),((['','a'],),None)])
task('Ruxsat etilgan asos','s, b','b faqat 2, 8, 10 yoki 16 boʻlishi mumkin. Boshqa asosga ASOS, shu asosda int oʻqiy olmaydigan satrga RAQAM, qolganiga qiymatni qaytaring.',
     "if b not in (2,8,10,16): return 'ASOS'~try: return int(s,b)~except ValueError: return 'RAQAM'",[(('101',2),5),(('8',8),'RAQAM'),(('A',16),10),(('11',3),'ASOS')])
task('Tuzatilgan roʻyxat','a','Satrlarni int bilan oʻqing. Yaroqsiz satr oʻrniga oxirgi yaroqli sonni qoʻying. Birinchi yaroqli qiymatgacha 0 ishlating. Natijani roʻyxatda bering.',
     'out=[]~last=0~for s in a:~    try: last=int(s)~    except ValueError: pass~    out.append(last)~return out',[((['?','4','x'],),[0,4,4]),(([],),[]),((['-2','?','0'],),[-2,-2,0]),((['a','b'],),[0,0])])
task('Hisobdan yechish jurnali','balans, a','Boshlangʻich balans manfiy emas. Satrlar soʻralgan summalar. Faqat musbat butun va balansga yetadigan summani yeching. [yakuniy balans, rad etilgan urinishlar] qaytaring.',
     'bad=0~for s in a:~    try: n=int(s)~    except ValueError: bad+=1; continue~    if 0<n<=balans: balans-=n~    else: bad+=1~return [balans,bad]',[((10,['7','4','3']),[0,1]),((4,['?','-2','0']),[4,3]),((0,[]),[0,0]),((5,['5','1']),[0,1])])
task('Butun paketni tekshirish','a','Barcha satrlarni butun songa oʻgiring. Kamida bitta xato boʻlsa qiymatlar oʻrniga barcha xatoli 1 asosli satr raqamlarini bering. Natija [OK yoki XATO, roʻyxat].',
     "vals=[]; bad=[]~for i,s in enumerate(a,1):~    try: vals.append(int(s))~    except ValueError: bad.append(i)~return ['XATO',bad] if bad else ['OK',vals]",[((['3','x','?'],),['XATO',[2,3]]),(([],),['OK',[]]),((['-3','0'],),['OK',[-3,0]]),((['?','7'],),['XATO',[1]])])
task('Uch urinishli terminal','a','Faqat dastlabki uchta satrni oʻqing. 1000..9999 oraliqqa tushgan birinchi butun qiymatni qaytaring. Uch urinish ham muvaffaqiyatsiz boʻlsa BLOK, kirish oldin tugasa TUGADI.',
     "for s in a[:3]:~    try: n=int(s)~    except ValueError: continue~    if 1000<=n<=9999: return n~return 'BLOK' if len(a)>=3 else 'TUGADI'",[((['?','999','1000'],),1000),(([],),'TUGADI'),((['x','y','0','1234'],),'BLOK'),((['9999'],),9999)])
task('Bekor qilinadigan savat','d, a','d ombordagi kodlar va miqdorlar lugʻati. a buyurtmadagi kodlar roʻyxati, har uchrash bir dona. Ketma-ket ayiring. Kod yoʻq yoki mahsulot tugagan boʻlsa asl lugʻatni qaytaring. Aks holda yangilangan lugʻatni qaytaring.',
     'new=d.copy()~for k in a:~    try: n=new[k]~    except KeyError: return d~    if n<1: return d~    new[k]-=1~return new',[(({'A':2},['A','A']),{'A':0}),(({'A':1},['A','A']),{'A':1}),(({'A':3},['A','X']),{'A':3}),(({},[]),{})])
task('Yetishmagan oʻlchov oraligʻi','a','Ketma-ket nechta satrni int bilan oʻqib boʻlmaganini kuzating. Eng uzun shunday ketma-ketlikning uzunligini bering.',
     'best=run=0~for s in a:~    try: int(s)~    except ValueError: run+=1; best=max(best,run)~    else: run=0~return best',[((['a','b','3','x'],),2),(([],),0),((['0','2'],),0),((['x','1','a','b','c'],),3)])
task('Ombor importi','a','Har bir satr kod:son shaklida boʻlsin. Kod boʻsh boʻlmasin, son int bilan oʻqilsin. Toʻgʻri satrlarni kod boʻyicha jamlang. [lugʻat, tashlangan satrlar soni] qaytaring.',
     "d={}; bad=0~for s in a:~    try: k,v=s.split(':'); n=int(v)~    except ValueError: bad+=1; continue~    if not k: bad+=1; continue~    d[k]=d.get(k,0)+n~return [d,bad]",[((['A:2','A:-1','B:0'],),[{'A':1,'B':0},0]),(([':2','A:','A:1:2'],),[{},3]),(([],),[{},0]),((['X','B:9'],),[{'B':9},1])])
task('Zaxira manzili','d, a','a dagi kalitlarni tartib bilan d dan qidiring. Birinchi mavjud va qiymati int bilan oʻqiladigan kalit uchun [kalit, son] qaytaring. Lugʻat qiymatlari satrlar. Topilmasa None.',
     'for k in a:~    try: n=int(d[k])~    except (KeyError,ValueError): continue~    return [k,n]~return None',[(({'A':'?','B':'0'},['X','A','B']),['B',0]),(({},['K']),None),(({'A':'-1'},['A']),['A',-1]),(({'B':'2'},[]),None)])
task('Yigʻma hisobni tiklash','a','Satr butun son boʻlsa jamiga qoʻshing. BEKOR buyrugʻi oxirgi bekor qilinmagan sonni olib tashlaydi. Tarix boʻshligida BEKOR yoki yaroqsiz satr bitta xato. [jami,xatolar] qaytaring.',
     "history=[]; bad=0~for s in a:~    if s=='BEKOR':~        try: history.pop()~        except IndexError: bad+=1~    else:~        try: history.append(int(s))~        except ValueError: bad+=1~return [sum(history),bad]",[((['2','8','BEKOR'],),[2,0]),((['BEKOR','x'],),[0,2]),((['-3','?','BEKOR','5'],),[5,1]),(([],),[0,0])])
task('Tenglama dispetcheri','a, b','a va b satrlarida butun koeffitsiyentlar berilgan. ax+b=0 ni yeching. Oʻqish xatosiga FORMAT, cheksiz yechimga CHEKSIZ, yechimsiz holatga YOQ qaytaring. Yagona yechimni son qilib bering.',
     "try: a,b=int(a),int(b)~except ValueError: return 'FORMAT'~if a==0: return 'CHEKSIZ' if b==0 else 'YOQ'~return -b/a",[(('2','3'),-1.5),(('0','0'),'CHEKSIZ'),(('0','2'),'YOQ'),(('x','2'),'FORMAT')])
task('Hisobotdagi oʻrtacha tezlik','a','Har bir satr masofa/vaqt koʻrinishida. Masofa manfiy boʻlmagan butun, vaqt musbat butun boʻlsin. Yaroqli yozuvlar jami masofasini jami vaqtiga boʻling. [tezlik, rad etilgan satrlar soni] qaytaring. Yaroqli yozuvsiz tezlik None.',
     "dist=time=bad=0~for s in a:~    try: x,y=map(int,s.split('/'))~    except ValueError: bad+=1; continue~    if x<0 or y<=0: bad+=1; continue~    dist+=x; time+=y~return [dist/time if time else None,bad]",[((['10/2','2/4'],),[2.0,0]),((['0/2','4/0'],),[0.0,1]),((['x','-2/3'],),[None,2]),(([],),[None,0])])
