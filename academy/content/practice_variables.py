"""2.4: naming, assignment and snapshots. Expected outputs are authored separately."""
from html import escape
TASKS=[]
T=[('Ali','Gul','Nur'),('01','02','03'),('A','A','B'),('Oq gul','Qizil','Moviy')]
N=[(8,3,2),(0,0,0),(12,4,3),(7,1,5)]

def lab(title, fields, goal, body, answers, *, text=False, broken=None):
    fields=fields.split()
    rows=T if text else N
    read='input()' if text else 'int(input())'
    setup=''.join(f'{f} = {read}\n' for f in fields)
    i=len(TASKS)+1
    TASKS.append(dict(id=f'practice30-2.4-v{i:02}',topic='2.4',kind='prog',collection='practice30',
        title=title,lv=1+(i-1)//10,prompt=escape('Har qatorda bittadan '+('matn' if text else 'butun son')+' beriladi. Kirish tartibi: '+', '.join(fields)+'. '+goal),
        starter=setup+(broken or '# Quyidagi yechimni yozing.').replace('~','\n')+'\n',
        solution=setup+body.replace('~','\n')+'\n',hint=None,files=[],
        tests=[dict(stdin='\n'.join(map(str,row[:len(fields)]))+'\n',expect=str(answer)+'\n')
               for row,answer in zip(rows,answers,strict=True)]))

lab('Ism uchun toʻgʻri identifikator','matn','Nom ichidagi boʻshliqni pastki chiziqqa almashtiring. Ismni saqlab chiqaring.','talaba_ismi = matn~print(talaba_ismi)',['Ali','01','A','Oq gul'],text=True,broken='talaba ismi = matn~print(talaba_ismi)')
lab('Raqam bilan boshlangan xona','kod','1xona nomini xona_1 ga tuzating va xona kodini chiqaring.','xona_1 = kod~print(xona_1)',['Ali','01','A','Oq gul'],text=True,broken='1xona = kod~print(1xona)')
lab('Kalit soʻz band','nom guruh','Band boʻlgan class nomini guruh_nomi bilan almashtiring. Guruhni chiqaring.','guruh_nomi = guruh~print(guruh_nomi)',['Gul','02','A','Qizil'],text=True,broken='class = guruh~print(class)')
lab('Registrda yoʻqolgan ism','ism familiya','Katta-kichik harflar xatosini tuzating. Familiya va ismni shu tartibda chiqaring.','print(familiya, ism)',['Gul Ali','02 01','A A','Qizil Oq gul'],text=True,broken='print(Familiya, ism)')
lab('Narx nomidagi tire','narx','Birlik narxini birlik_narxi nomida saqlab chiqaring.','birlik_narxi = narx~print(birlik_narxi)',[8,0,12,7],broken='birlik-narxi = narx~print(birlik-narxi)')
lab('Eski xona belgisini almashtirish','eski yangi','xona avval eski nomni oladi. Uni yangi qiymat bilan yangilab chiqaring.','xona = eski~xona = yangi~print(xona)',['Gul','02','A','Qizil'],text=True)
lab('Nusxadagi ombor kodi','kod yangi','Kod nusxasini saqlang, kodni yangi qiymatga almashtiring va asl nusxani chiqaring.','nusxa = kod~kod = yangi~print(nusxa)',['Ali','01','A','Oq gul'],text=True)
lab('Hisoblagichning ertangi qiymati','bugun','bugun qiymatini bittaga oshirib, yangilangan qiymatni chiqaring.','bugun = bugun + 1~print(bugun)',[9,1,13,8])
lab('Mahsulot kartasidagi ikki nom','nom kod','Kod va nomni alohida saqlang. Avval nom, keyin kodni alohida qatorda chiqaring.','print(nom)~print(kod)',['Ali\nGul','01\n02','A\nA','Oq gul\nQizil'],text=True)
lab('Birlikni nomda koʻrsatish','minut','sekund nomli oʻzgaruvchiga berilgan daqiqalarning sekunddagi qiymatini yozib chiqaring.','sekund = minut * 60~print(sekund)',[480,0,720,420])
lab('Kirimdan keyingi sanash','qoldiq keldi','Qoldiqni kirim bilan yangilang. Eski va yangi qoldiqni bitta qatorda chiqaring.','oldin = qoldiq~qoldiq = qoldiq + keldi~print(oldin, qoldiq)',['8 11','0 0','12 16','7 8'])
lab('Ikki xil harorat qaydi','ertalab kechqurun','Farqni kechqurungi qiymatdan ertalabgisini ayirib saqlang. Ertalabgi qiymat va farqni chiqaring.','farq = kechqurun - ertalab~print(ertalab, farq)',['8 -5','0 0','12 -8','7 -6'])
lab('Almashtirilgan javonlar','chap ong','Vaqtinchalik oʻzgaruvchi orqali chap va oʻng qiymatlarni almashtiring. Yangi chap va oʻngni chiqaring.','vaqtincha = chap~chap = ong~ong = vaqtincha~print(chap, ong)',['Gul Ali','02 01','A A','Qizil Oq gul'],text=True)
lab('Tarifni yangilash vaqti','eski dona yangi','Buyurtma eski tarif bilan qabul qilingan. Uning summasini saqlang, tarifni yangilang. Summa va yangi tarifni chiqaring.','tarif = eski~summa = dona * tarif~tarif = yangi~print(summa, tarif)',['24 2','0 0','48 3','7 5'])
lab('Qayta sanalgan qutilar','katta kichik','Har katta qutida 10 dona, har kichigida 2 dona bor. Har turdagi donalarni alohida hisoblab, ularning yigʻindisini chiqaring.','katta_dona = katta * 10~kichik_dona = kichik * 2~print(katta_dona + kichik_dona)',[86,0,128,72])
lab('Marshrut nomi yangilandi','boshlanish oxir yangi','Oxirgi bekat nomi almashtirildi. Boshlanish, eski oxirgi va yangi oxirgi bekatni alohida qatorlarda chiqaring.','oldingi = oxir~oxir = yangi~print(boshlanish)~print(oldingi)~print(oxir)',['Ali\nGul\nNur','01\n02\n03','A\nA\nB','Oq gul\nQizil\nMoviy'],text=True)
lab('Sinfdagi boʻsh stullar','jami band keldi','Avvalgi boʻsh joylar sonini saqlang. Yangi kelganlarning har biriga bittadan joy bering. Eski va yangi boʻsh joyni chiqaring. Joy yetarli.','bosh = jami - band~oldin = bosh~bosh = bosh - keldi~print(oldin, bosh)',['5 3','0 0','8 5','6 1'])
lab('Kvitansiyada qaytim','pul narx dona','Xarajatni alohida oʻzgaruvchida hisoblang. Xarajat va puldan qolgan ishorali farqni chiqaring.','xarajat = narx * dona~qoldiq = pul - xarajat~print(xarajat, qoldiq)',['6 2','0 0','12 0','5 2'])
lab('Hisob nomi qiymatni yashirdi','bir ikki','Boshlangʻich kod ikkinchi qiymatni notoʻgʻri nomga yozgan. Birinchi va ikkinchi qiymatning ayirmasini chiqaring.','birinchi = bir~ikkinchi = ikki~print(birinchi - ikkinchi)',[5,0,8,6],broken='birinchi = bir~birinchi = ikki~print(birinchi - ikkinchi)')
lab('Sarlavha va uning nusxasi','matn yangi','Matnni ikki nomga bogʻlang. Bitta nomni yangilang. Yangi matnni, keyin eski nusxani alohida satrda chiqaring.','nusxa = matn~matn = yangi~print(matn)~print(nusxa)',['Gul\nAli','02\n01','A\nA','Qizil\nOq gul'],text=True)
lab('Uch navbatchini aylantirish','a b c','Eski b birinchi, eski c ikkinchi, eski a uchinchi boʻlsin. Qiymatlarni bittadan tayinlab aylantiring va yangi tartibni chiqaring.','saqla = a~a = b~b = c~c = saqla~print(a,b,c)',['Gul Nur Ali','02 03 01','A B A','Qizil Moviy Oq gul'],text=True)
lab('Ikki ombor orasida yuk','chap ong miqdor','Miqdorni chap ombordan oʻngga oʻtkazing. Yakunda chap qoldiq, oʻng qoldiq va ularning jamini chiqaring.','chap = chap - miqdor~ong = ong + miqdor~jami = chap + ong~print(chap, ong, jami)',['6 5 11','0 0 0','9 7 16','2 6 8'])
lab('Qarz daftarining ikki holati','qarz tolov yangi','Toʻlovdan keyingi qarzni saqlang, soʻng yangi qarzni qoʻshing. Oraliq va yakuniy qarzni chiqaring.','qarz = qarz - tolov~oraliq = qarz~qarz = qarz + yangi~print(oraliq, qarz)',['5 7','0 0','8 11','6 11'])
lab('Narxni qayta tiklash','narx ustama chegirma','Asl narxni saqlang. Ustama qoʻshib, soʻng chegirma ayiring. Aksiya narxi va tiklangan asl narxni chiqaring.','asl = narx~narx = narx + ustama~narx = narx - chegirma~print(narx)~narx = asl~print(narx)',['9\n8','0\n0','13\n12','3\n7'])
lab('Reja va bajarilgan ish','reja tong oqshom','Tongdan keyin qolgan reja va oqshomdan keyin qolgan rejani saqlang. Soʻng bajarilgan jami ishni ham chiqaring. Uch qiymat bir qatorda chiqsin.','qolgan = reja - tong~tongdan_keyin = qolgan~qolgan = qolgan - oqshom~bajarildi = reja - qolgan~print(tongdan_keyin, qolgan, bajarildi)',['5 3 5','0 0 0','8 5 7','6 1 6'])
lab('Smena nomlarini qaytarish','bir ikki uch','Birinchi va uchinchi smena joy almashadi. Ikkinchi smena saqlanadi. Yangi tartibni uchta satrda chiqaring.','zaxira = bir~bir = uch~uch = zaxira~print(bir)~print(ikki)~print(uch)',['Nur\nGul\nAli','03\n02\n01','B\nA\nA','Moviy\nQizil\nOq gul'],text=True)
lab('Hisoblagichni qayta boshlash','start bir ikki','Hisoblagichga bir qiymatini qoʻshing va natijani saqlang. Hisoblagichni nolga tushirib ikki qiymatini qoʻshing. Ikkala natija va ularning yigʻindisini yozing.','hisob = start + bir~birinchi = hisob~hisob = 0~hisob = hisob + ikki~print(birinchi, hisob, birinchi + hisob)',['11 2 13','0 0 0','16 3 19','8 5 13'])
lab('Taksi ikki tarifda','km tarif yangi','Bir xil masofaning eski va yangi tarifdagi narxini hisoblang. Eski narx, yangi narx va narx oʻzgarishini chiqaring.','eski_narx = km * tarif~tarif = yangi~yangi_narx = km * tarif~print(eski_narx, yangi_narx, yangi_narx - eski_narx)',['24 16 -8','0 0 0','48 36 -12','7 35 28'])
lab('Hisobdagi ikki sana','qoldiq kirim chiqim','Ertalabki qoldiqni saqlang. Kirimdan keyin oraliq qoldiqni, chiqimdan keyin yakuniy qoldiqni saqlang. Uchalasi alohida qatorlarda chiqsin.','ertalab = qoldiq~qoldiq = qoldiq + kirim~oraliq = qoldiq~qoldiq = qoldiq - chiqim~print(ertalab)~print(oraliq)~print(qoldiq)',['8\n11\n9','0\n0\n0','12\n16\n13','7\n8\n3'])
lab('Joʻnatmani qisman qaytarish','ombor ketdi qaytdi','Ombordan ketdi dona joʻnatildi, keyin qaytdi dona qaytdi (avvalgi joʻnatmalardan ham boʻlishi mumkin). Joʻnatishdan keyingi qoldiq, oxirgi qoldiq va dastlabki holatga nisbatan ishorali oʻzgarishni chiqaring.','dastlab = ombor~ombor = ombor - ketdi~jonatilgach = ombor~ombor = ombor + qaytdi~print(jonatilgach, ombor, ombor - dastlab)',['5 7 -1','0 0 0','8 11 -1','6 11 4'])
