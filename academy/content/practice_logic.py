"""2.10: truth values, missing observations and three-state decisions."""
from html import escape
from textwrap import indent

TASKS = []

def task(title, args, prompt, body, cases):
    number = len(TASKS) + 1
    sig = f'def yechim({args}):'
    TASKS.append(dict(id=f'practice30-2.10-b{number:02}',topic='2.10',kind='func',name='yechim',
        collection='practice30',lv=1+(number-1)//10,title=title,prompt=escape(prompt)+' <code>'+escape(sig[4:-1])+'</code>.',
        starter=sig+'\n    pass\n',solution=sig+'\n'+indent(body.replace('~','\n'),'    ')+'\n',
        tests=[dict(call='yechim('+', '.join(map(repr,values))+')',expect=repr(answer)) for values,answer in cases],
        files=[],hint=None))

task('Oʻtish chegarasidagi ball','ball','Ball 60 yoki undan yuqori boʻlsa True qaytaring.','return ball >= 60',[((59,),False),((60,),True),((0,),False),((100,),True)])
task('Ariza qabul qilinganmi','raqam','Ariza raqami int yoki None. Raqam berilgan boʻlsa True. Nol ham haqiqiy raqam.','return raqam is not None',[((None,),False),((0,),True),((1,),True),((42,),True)])
task('Javobning aksi','belgi','True yoki False berilgan. Qarama-qarshi mantiqiy qiymatni qaytaring.','return not belgi',[((True,),False),((False,),True)])
task('Xabar oynasi bandmi','matn','Matnda hech boʻlmasa bitta belgi boʻlsa True. Boʻshliq ham belgi.','return bool(matn)',[(('',),False),((' ',),True),(('0',),True),(('salom',),True)])
task('Savat boʻshmi','savat','Savat roʻyxati boʻsh boʻlsa True qaytaring. Ichida 0 yoki None boʻlishi ham mumkin.','return not savat',[(([],),True),(([0],),False),(([None],),False),((['non'],),False)])
task('Rejadan oshish belgisi','reja, natija','Natija rejadan qatʼiy yuqori boʻlsa True qaytaring.','return natija > reja',[((8,8),False),((8,9),True),((1,0),False),((0,1),True)])
task('Chiptalar kodi tengmi','a, b','Ikki satr aynan teng boʻlsa True. Katta-kichik harf va boshidagi nol ahamiyatli.','return a == b',[(('07','7'),False),(('A','a'),False),(('A0','A0'),True),(('',''),True)])
task('Oʻlchov kelmaganmi','qiymat','Faqat None uchun True qaytaring. Nol, False va boʻsh satr kelgan qiymat hisoblanadi.','return qiymat is None',[((None,),True),((0,),False),((False,),False),(('',),False)])
task('Juft raqamli navbat','n','Butun n juft boʻlsa True. Nol ham juft.','return n % 2 == 0',[((0,),True),((-3,),False),((12,),True),((1,),False)])
task('Belgili katakning ochkosi','belgi, ochko','Belgi True boʻlsa berilgan butun ochkoni, False boʻlsa 0 qaytaring.','return belgi * ochko',[((True,7),7),((False,7),0),((True,0),0),((True,3),3)])
task('Ikkita ruxsat talab qilinadi','karta, pin','Karta ham, PIN ham tasdiqlansa True. Ikkala argument bool.','return karta and pin',[((False,False),False),((True,False),False),((False,True),False),((True,True),True)])
task('Aloqa kanali ochiqmi','wifi, kabel','Kamida bitta kanal faol boʻlsa True. Ikkala argument bool.','return wifi or kabel',[((False,False),False),((True,False),True),((False,True),True),((True,True),True)])
task('Faqat bitta vakil','a, b','Ikki vakilning aynan bittasi qatnashsa True. Argumentlar bool.','return a != b',[((True,True),False),((False,False),False),((True,False),True),((False,True),True)])
task('Ikki topshiriq ballari','a, b','Har bajarilgan topshiriq 1 ball. Ikki bool belgidan jami ballni int shaklida hisoblang.','return a+b',[((True,False),1),((True,True),2),((False,False),0),((False,True),1)])
task('Davomatdagi nomaʼlum belgi','holat','True uchun KELDI, False uchun KELMADI, None uchun KUTILMOQDA yozing.','if holat is None:~    return "KUTILMOQDA"~return "KELDI" if holat else "KELMADI"',[((True,),'KELDI'),((False,),'KELMADI'),((None,),'KUTILMOQDA')])
task('Ballni faqat zarur boʻlsa toʻldirish','ball, zaxira','Ball None boʻlsa zaxira ballini oling. Mavjud ball 0 boʻlsa ham saqlansin.','return zaxira if ball is None else ball',[((None,8),8),((0,8),0),((7,0),7),((None,0),0)])
task('Ikki kuzatuvdan biri yoʻq','a, b','Faqat bitta oʻlchov None boʻlsa True. Ikkalasi ham yoʻq boʻlsa False.','return (a is None) != (b is None)',[((None,0),True),((0,None),True),((None,None),False),((0,0),False)])
task('Kechikish uchun istisno','kech, uzr','Oʻquvchi kechikkan va uzri tasdiqlanmagan boʻlsa True. Ikkala qiymat bool.','return kech and not uzr',[((True,False),True),((True,True),False),((False,False),False),((False,True),False)])
task('Javob yozilgan yoki yuborilgan','matn, yuborildi','Matn boʻsh boʻlmasa yoki yuborildi belgisi True boʻlsa True qaytaring. Natija har doim bool boʻlsin.','return bool(matn) or yuborildi',[(('',False),False),(('',True),True),(('0',False),True),(('OK',True),True)])
task('Natija diapazonini tasdiqlash','ball','Ball None yoki butun son. Faqat 0..100 oraligʻidagi mavjud ball uchun True qaytaring.','return ball is not None and 0 <= ball <= 100',[((None,),False),((0,),True),((100,),True),((101,),False),((-1,),False)])
task('Ikki nazoratchining qarori','a, b','Qarorlar True, False yoki None. Biror rad javobi boʻlsa False. Ikkalasi ham rozi boʻlsa True. Qolgan vaziyatlarda None.','if a is False or b is False:~    return False~if a is None or b is None:~    return None~return True',[((False,None),False),((None,True),None),((True,True),True),((None,None),None),((True,False),False)])
task('Zaxira liniyada tasdiq','a, b','True, False yoki None keladi. Birorta kanal ishlashi tasdiqlansa True. Ikkalasi ishlamasligi tasdiqlansa False. Boshqa holatda None.','if a is True or b is True:~    return True~if a is None or b is None:~    return None~return False',[((None,True),True),((False,False),False),((None,False),None),((True,False),True),((None,None),None)])
task('Hisobotdagi uchta boʻsh maydon','a, b, c','Uch maydonning nechasi aynan None ekanini int sifatida qaytaring.','return (a is None)+(b is None)+(c is None)',[((None,None,None),3),((0,False,''),0),((None,0,None),2),(('',None,False),1)])
task('Avval oxirgi bahoni tanlash','bir, ikki, uch','Baholar vaqt tartibida. Eng oxirgi mavjud bahoni qaytaring. Uchovi ham None boʻlsa None. Nol mavjud bahodir.','if uch is not None:~    return uch~return ikki if ikki is not None else bir',[((7,8,0),0),((2,0,None),0),((5,None,None),5),((None,None,None),None)])
task('Sensor qayta yoqildimi','eski, yangi','Ikki holat bool yoki None. Biror kuzatuv yoʻq boʻlsa None. Aks holda faqat False dan True ga oʻtishga True qaytaring.','if eski is None or yangi is None:~    return None~return not eski and yangi',[((False,True),True),((True,True),False),((True,False),False),((None,True),None),((False,None),None)])
task('Javobni baholash oynasi','javob, kalit','Javob None yoki matn, kalit esa matn. Javob berilmaganida None, matn kelganida kalitga aynan mosligini bool qilib qaytaring.','return None if javob is None else javob == kalit',[((None,''),None),(('',''),True),(('','A'),False),(('a','A'),False),(('0','0'),True)])
task('Yetkazma uchun qaror','bekor, manzil, tolov','bekor bool, manzil matn, tolov bool yoki None. Bekor qilinganida BEKOR, manzil boʻshligida MANZIL, tolov None boʻlsa KUTING, False boʻlsa RAD, qolganida JONAT yozing. Shu tartibda tekshiring.','if bekor:~    return "BEKOR"~if not manzil:~    return "MANZIL"~if tolov is None:~    return "KUTING"~return "JONAT" if tolov else "RAD"',[((True,"",None),'BEKOR'),((False,"",True),'MANZIL'),((False,"A",None),'KUTING'),((False,"A",False),'RAD'),((False,"A",True),'JONAT')])
task('Oʻzgarish ulushi mavjudmi','eski, yangi','Ikki son yoki None beriladi. Biror qiymat yoʻq yoki eski qiymat nol boʻlsa None. Aks holda (yangi−eski)/eski nisbatini qaytaring.','if eski is None or yangi is None or eski == 0:~    return None~return (yangi-eski)/eski',[((0,8),None),((8,0),-1.0),((4,6),0.5),((None,5),None),((3,None),None)])
task('Uch ovozdan kafolatli natija','a, b, c','Har ovoz True, False yoki None. Ikki tasdiq yigʻilsa True, ikki rad yigʻilsa False. Aks holda natija hali nomaʼlum — None.','if (a is True)+(b is True)+(c is True) >= 2:~    return True~if (a is False)+(b is False)+(c is False) >= 2:~    return False~return None',[((True,None,True),True),((False,None,False),False),((True,False,None),None),((None,None,None),None),((True,False,False),False)])
task('Imtihon javoblari sarhisobi','a, b, c','Uch javobning har biri True (toʻgʻri), False (xato) yoki None (tashlab ketilgan). (toʻgʻri soni, xato soni, tashlab ketilgan soni) kortejini qaytaring.','togri=(a is True)+(b is True)+(c is True)~xato=(a is False)+(b is False)+(c is False)~return togri,xato,3-togri-xato',[((True,False,None),(1,1,1)),((None,None,None),(0,0,3)),((True,True,False),(2,1,0)),((False,None,False),(0,2,1))])
# A Boolean input has only two possible values. Check the result types too.
TASKS[2]['tests'].append(dict(call='type(yechim(False)).__name__',expect="'bool'"))
