"""Book-informed editorial layer. Changes lesson prose only; stable topic/exercise IDs.
Sources and reviewed page ranges are recorded in LESSON-REVISION.md.
"""
UPDATES={}
def lesson(slug,title,text,code=None,after=''):
    body=f'\n\n## {title}\n{text}\n'
    if code: body+='\n```py\n'+code+'\n```\n'
    if after: body+='\n'+after+'\n'
    UPDATES[slug]=body

lesson('sintaksis','Algoritmdan Python dasturigacha',
'''Algoritm — maʼlum turdagi masalani yechish uchun aniq belgilangan qadamlar tartibi. Avval kiruvchi maʼlumot, keyin bajariladigan amal va nihoyat kutiladigan natija aniqlanadi. Kod shu rejaning Python tilidagi ifodasidir. Masalan, mahsulot narxi va sonidan xarid summasini hisoblash chiziqli algoritmdir: qiymatlarni olish, koʻpaytirish, natijani chiqarish.

Algoritmni oddiy jumlalar, psevdokod yoki blok-sxema bilan ifodalash mumkin. Blok-sxemada boshlash/tugatish uchun oval, hisoblash uchun toʻrtburchak, kiritish/chiqarish uchun parallelogramm, shart uchun romb ishlatiladi. Dastlab chiziqli ketma-ketlikni tushuning; shart va takrorlash keyingi boʻlimlarda oʻrganiladi.

Interaktiv oynada yozilgan ifodaning qiymati avtomatik koʻrinishi mumkin. Dastur faylida yoki ilovaning kod muharririda natijani chiqarish uchun odatda `print()` yoziladi. `>>>` interaktiv oynaning belgisi; uni dasturga nusxalash kerak emas.''',
'print(2400 * 3)',
'''!> Bitta fizik qator har doim bitta buyruq degani emas: qavs ichidagi ifoda bir necha qatorga davom etishi mumkin. Kodning bajarilish tartibini shartlar, sikllar va funksiya chaqiriqlari ham belgilaydi.''')
lesson('print','Natija formatini boshqarish',
'''`print()` argumentlarni ekranga chiqaradi. `sep` argumentlar orasidagi ajratgich, `end` esa chaqiriq oxiridagi belgini belgilaydi. Standart holatda ular mos ravishda bitta boʻshliq va yangi qatordir. Qoʻshtirnoq ichidagi matn oʻzgarmas yozuv; qoʻshtirnoqsiz son esa son qiymatidir.''',
'print("Kurs", "Python", sep=": ")\nprint("Tayyor", end=" → ")\nprint("Boshlash")',
'''Birinchi qatorda ikki matn orasiga `: ` qoʻyiladi. Ikkinchi chaqiriq yangi qatorga oʻtmaydi, shuning uchun uchinchi chaqiriq natijasi shu qatorga davom etadi. Avtomatik tekshiruvda shart talab qilmagan qoʻshimcha sarlavhalarni chiqarish notoʻgʻri javobga olib kelishi mumkin.''')
lesson('ozgaruvchilar','Nom, qiymat va qayta qiymat berish',
'''Oʻzgaruvchi nomi obyektga bogʻlanadi. `=` matematik tenglikni tekshirmaydi: avval oʻng tomondagi ifoda hisoblanadi, keyin chapdagi nom natijaga bogʻlanadi. Nom maʼnoli boʻlsa, dasturdagi maʼlumotning vazifasi tushunarli boʻladi: `narx`, `dona`, `jami`.

`print`, `str` yoki `list` kabi ichki nomlarni oʻzgaruvchi sifatida ishlatish ularning odatiy vazifasini shu sohada yashiradi. Oʻzgaruvchi nomi raqamdan boshlanmaydi va katta-kichik harflar farqlanadi.''',
'narx = 3500\ndona = 4\njami = narx * dona\ndona = 5\nprint(jami)\nprint(narx * dona)',
'''`jami` oldingi hisoblash natijasini saqlaydi. `dona` keyin oʻzgargani uchun u avtomatik qayta hisoblanmaydi. Yangi natija kerak boʻlsa, ifoda yana bajariladi.''')
lesson('casting','Kiritilgan matnni son sifatida tushunish',
'''`input()` har doim satr qaytaradi. `int()` butun son, `float()` esa kasrli son kerak boʻlganda ishlatiladi. `"12"` va `12` bir xil tur emas. Python son yozuvida kasr ajratgichi nuqta: `3.5`; `3,5` bitta float yozuvi emas.

`int("3.5")` xato beradi, chunki bu satr butun son yozuvi emas. `int(3.5)` esa kasr qismini tashlab, 3 qaytaradi. Foydalanuvchidan kasrli qiymat olib keyin qisqartirish kerak boʻlsagina `int(float(matn))` mazmunli bo‘ladi.''',
'matn = "24"\nson = int(matn)\nprint(matn + "6")\nprint(son + 6)\nprint(int(-3.8))',
'''Oxirgi natija -3: `int()` nol tomonga qisqartiradi. Bu manfiy cheksizlik tomonga yaxlitlash bilan bir xil emas. Notoʻgʻri kiritishni boshqarish istisnolar boʻlimida oʻrganiladi.''')
lesson('sonlar','Aniqlik va sonning maʼnosi',
'''`int` butun miqdorlar uchun qulay: dona, indeks yoki sanash natijasi. `float` taxminiy haqiqiy qiymatlarni saqlaydi. Koʻpgina oʻnlik kasrlar ikkilik xotirada aynan ifodalanmaydi, shuning uchun oddiy koʻringan hisoblashda ham kichik farq paydo boʻlishi mumkin.

`complex` haqiqiy va mavhum qismlardan iborat; mavhum birlik Python’da `j` bilan yoziladi. Kompleks sonlar uchun odatiy kichik-katta tartibi belgilanmagan: ularni `<` bilan tartiblash mumkin emas.''',
'print(0.1 + 0.2)\nz = 3 + 4j\nprint(z.real, z.imag)\nprint(abs(z))',
'''Ekranga ikki kasr xonasi bilan chiqarish qiymatning hisoblash aniqligini oʻzgartirmaydi. Pul uchun aniq oʻnlik hisoblash kerak boʻlsa, keyingi `Decimal` mavzusiga murojaat qilinadi.''')
lesson('satrlar','Unicode belgisi va bayt farqi',
'''Python `str` qiymati Unicode matndir. `ord()` bitta belgining Unicode kod nuqtasini, `chr()` esa kod nuqtasiga mos belgini beradi. ASCII bu tizimning dastlabki 128 kodiga mos kichik qismidir; oʻzbekcha va boshqa tillardagi hamma belgini ASCII bilan ifodalab boʻlmaydi.

`len(s)` kod nuqtalari sonini beradi. Ekrandagi bitta murakkab belgi bir necha kod nuqtasidan tuzilishi mumkin. Fayldagi baytlar soni ham matn uzunligi bilan doim teng emas.''',
'print(ord("A"))\nprint(chr(233))\nprint(len("é"))\nprint(len("é".encode("utf-8")))',
'''Oxirgi qator matnning UTF-8 shaklidagi baytlari sonini oʻlchaydi. `encode` bilan ishlash fayllar mavzusida davom ettiriladi. Python’da satr uzunligi uchun `len()` ishlatiladi; `strlen()` ichki funksiya emas.''')
lesson('kesish','Indeks va chegara',
'''`s[start:stop:step]` kesishda start kiritiladi, stop esa kiritilmaydi. Shu sababli `s[1:4]` uchta indeksni qamrab oladi: 1, 2, 3. Qadam manfiy boʻlsa, yurish yoʻnalishi teskari boʻladi. Qadam nol boʻlishi mumkin emas.

Bitta mavjud boʻlmagan indeks xato beradi, kesishning chetga chiqadigan chegaralari esa odatda satr chegarasiga moslanadi. Kesish asl satrni oʻzgartirmaydi.''',
's = "MIRAE"\nprint(s[1:4])\nprint(s[:100])\nprint(s[::-1])',
'''Teskari nusxa uchun `s[::-1]` yetarli. `strrev()` Python’ning ichki funksiyasi emas.''')
lesson('satr-metodlari','Izlash natijasini toʻgʻri talqin qilish',
'''`s.find(qism)` birinchi topilgan qismning boshlanish indeksini qaytaradi. Topilmasa `-1` qaytadi. Indeks 0 boʻlishi mumkinligi sababli `if s.find(qism)` orqali mavjudlikni tekshirish notoʻgʻri: 0 yolgʻon, -1 esa rost sifatida baholanadi. Faqat mavjudlik kerak boʻlsa `qism in s`, indeks kerak boʻlsa `find()` ishlatiladi.

`replace()` va `strip()` yangi satr qaytaradi. Natijani saqlamasangiz, asl oʻzgaruvchidagi matn oʻzgarmaydi. `strip("ab")` aynan "ab" soʻzini emas, ikki chetdagi a va b belgilarini olib tashlaydi.''',
's = "Python darsi"\nprint(s.find("Python"))\nprint(s.find("Java"))\nprint("Python" in s)\nprint("  Mirae  ".strip())',
'''Python’da satrlar `==`, `<`, `>` bilan taqqoslanadi; ichki `strcmp()` funksiyasi yoʻq. Unicode tartibidagi taqqoslash har doim tabiiy alifbo tartibi bilan teng emas.''')
lesson('arifmetik','Butun boʻlishning manfiy sonlardagi maʼnosi',
'''`/` boʻlinma, `//` pastga qarab butun boʻlish, `%` esa qoldiq beradi. Butun a va n≠0 uchun `a == (a // n) * n + a % n`. Musbat boʻluvchida qoldiq 0 dan n−1 gacha. `//` nolga qarab qisqartirmaydi; manfiy natijada farq ayniqsa muhim.

Formulani kodga koʻchirishda koʻpaytirish belgisi tashlab ketilmaydi: `2(a+b)` oʻrniga `2 * (a+b)`. Daraja uchun `**` ishlatiladi; `^` boshqa operator.''',
'print(-11 // 4, -11 % 4)\nprint((-11 // 4) * 4 + (-11 % 4))\nprint(2 ** 3)',
'''Birinchi natija -3 va 1. Chunki -11/4 = -2.75; pastdagi butun son -3. Nolga boʻlishga urinish `ZeroDivisionError` beradi.''')
lesson('if-elif-else','Shartlar tartibi natijani belgilaydi',
'''`if/elif/else` zanjirida birinchi rost shartning bloki bajariladi. Keyingi shartlar tekshirilmaydi. Bir nechta mustaqil `if` esa bir nechta blokni bajarishi mumkin. Chegaralarni yozishdan oldin oraliqlar bir-birini qoplamasligini va boʻshliq qoldirmasligini tekshiring.''',
'ball = 85\nif ball >= 90:\n    print("A")\nelif ball >= 70:\n    print("B")\nelse:\n    print("C")',
'''85 birinchi shartga mos kelmaydi, ikkinchisiga mos keladi. Agar `ball >= 70` birinchi yozilsa, 95 ham shu tarmoqqa tushib qoladi. Keng shartdan oldin torroq shartni joylashtirish ko‘pincha qulay.''')
lesson('for','Hisoblagich va yigʻuvchi',
'''Siklda hisoblagich nechta element shartga mos kelganini, yigʻuvchi esa ularning umumiy qiymatini saqlaydi. Ularni sikldan oldin boshlangʻich qiymatga oʻrnating. Sikl ichida qayta nolga tenglash oldingi natijani yoʻqotadi.

`for` elementlarni navbat bilan oladi. `break` eng yaqin siklni tugatadi; `continue` joriy aylanishning qolgan qismini tashlab, keyingisiga oʻtadi. Siklning `else` qismi sikl `break` bilan uzilmaganida bajariladi.''',
'jami = 0\nsanoq = 0\nfor n in range(1, 6):\n    jami += n\n    sanoq += 1\nprint(jami, sanoq)',
'''Har aylanishdan soʻng `jami` koʻrib chiqilgan sonlarning yigʻindisiga teng. Shu gap siklning toʻgʻri ishlashini tushuntiruvchi invariantdir. Bu yerda 5 aylanishdan keyin jami 15 boʻladi.''')
lesson('while','Sikl tugashini asoslash',
'''`while` har aylanishdan oldin shartni tekshiradi; shart boshidayoq yolgʻon boʻlsa, tana bir marta ham bajarilmaydi. Har aylanish tugash holatiga yaqinlashtirishi kerak. Hisoblagich kamayishi, qolgan elementlar tugashi yoki foydalanuvchi toʻxtash belgisi berishi mumkin.

`continue` ishlatilganida ham zarur yangilanish bajarilishini tekshiring. Aks holda ayrim qiymatlarda sikl cheksiz qoladi.''',
'qoldi = 3\nwhile qoldi > 0:\n    print(qoldi)\n    qoldi -= 1\nprint("Tugadi")',
'''Shartni tekshirishdan oldingi qiymatlar 3, 2, 1, 0. Oxirgi holatda tana bajarilmaydi. Faqat natijaga emas, toʻxtash sababiga ham eʼtibor bering.''')
lesson('range','Oxirgi chegara va qadam',
'''`range(start, stop, step)` butun sonlar ketma-ketligini ifodalaydi; stop kiritilmaydi. Qadam musbat bo‘lsa qiymatlar stop dan kichik, manfiy boʻlsa stop dan katta qolganida davom etadi. Yoʻnalish chegaralarga mos kelmasa ketma-ketlik boʻsh boʻladi.''',
'for n in range(6, 0, -2):\n    print(n)',
'''Natija 6, 4, 2. 0 chiqarilmaydi. 1 dan n gacha, n ham kiradigan yurish uchun `range(1, n + 1)` yoziladi.''')
lesson('def','Funksiya shartnomasi: kirish, chiqish va yon taʼsir',
'''Funksiyani tushuntirish uchun uch narsa aniq boʻlsin: qanday argumentlar olinadi, qanday qiymat qaytariladi va tashqi holat oʻzgaradimi. `return` natijani chaqirgan kodga beradi va joriy chaqiriqni tugatadi. `print()` esa faqat chiqarish amali; u qaytariladigan hisoblash natijasining oʻrnini bosmaydi.

Funksiya `return` ga yetmasdan tugasa yoki faqat `return` yozilsa, natija `None`. Funksiya nomi chaqirish vaqtiga kelib mavjud boʻlishi kerak. Faqat `def` yozish tanadagi hisoblashni ishga tushirmaydi.''',
'def tolov(narx, dona):\n    return narx * dona\n\nsumma = tolov(2800, 3)\nprint(summa + 1000)',
'''Natijadan keyingi hisoblashda foydalanildi. Funksiyaga ajratish avvalo kodni tushunish, qayta ishlatish va tekshirishni yengillashtiradi; u oʻz-oʻzidan dasturni tezlashtirmaydi.''')
lesson('standart','Standart argument qachon yaratiladi?',
'''Standart qiymat funksiya aniqlangan paytda hisoblanadi, har chaqiriqda yangidan yaratilmaydi. Shu sababli standart roʻyxatga element qoʻshish keyingi chaqiriqlarda oldingi maʼlumotning qolishiga sabab boʻlishi mumkin. Oʻzgaruvchan obyekt uchun odatda `None` va tana ichida yangi obyekt yaratish usuli ishlatiladi.''',
'def qayd(matn, yozuvlar=None):\n    if yozuvlar is None:\n        yozuvlar = []\n    yozuvlar.append(matn)\n    return yozuvlar\n\nprint(qayd("Birinchi"))\nprint(qayd("Ikkinchi"))',
'''Bu roʻyxatli misolni maʼlumotlar tuzilmalari boʻlimidan keyin qayta oʻqing. Muhim qoida: standart argument barcha chaqiriqlar orasida umumiy obyekt boʻlib qolishi mumkin.''')
lesson('rekursiya','Bazaviy holat va kichrayuvchi masala',
'''Rekursiv funksiya kichikroq masala uchun oʻzini chaqiradi. Buning ikki sharti bor: javobi bevosita maʼlum bazaviy holat va shu holatga yaqinlashtiruvchi qadam. Bir xil argument bilan qayta chaqirish masalani kichraytirmaydi.

Har chaqiriq alohida bajarilish holatini saqlaydi. Juda chuqur rekursiya `RecursionError` ga olib kelishi mumkin; katta ketma-ket yurishlarda sikl qulayroq boʻlishi mumkin.''',
'def yigindi(n):\n    if n == 0:\n        return 0\n    return n + yigindi(n - 1)\n\nprint(yigindi(4))',
'''Bu funksiya faqat manfiy boʻlmagan butun n uchun moʻljallangan. 4 chaqirigʻi 3 ga, keyin 2, 1, 0 ga tushadi. Qaytishda yigʻindi 1, 3, 6, 10 boʻlib tiklanadi.''')
lesson('royxat','Bir obyektga ikki nom yoki alohida nusxa',
'''`b = a` roʻyxat nusxasini yaratmaydi; ikkala nom bir obyektga bogʻlanadi. Bir nom orqali elementni oʻzgartirish ikkinchisi orqali ham koʻrinadi. `a.copy()` yoki `a[:]` yangi tashqi roʻyxat yaratadi. Bu yuzaki nusxa: ichki oʻzgaruvchan elementlar hali umumiy boʻlishi mumkin.''',
'a = [10, 20]\nb = a\nc = a.copy()\nb[0] = 99\nprint(a)\nprint(c)',
'''`a` 99 bilan boshlanadi, `c` esa 10 bilan qoladi. Ichma-ich roʻyxatlarda mustaqillikni alohida tekshirish kerak; matritsa mavzusi shu farqni davom ettiradi.''')
lesson('royxat-metodlari','Oʻzgartiruvchi metod va qaytadigan qiymat',
'''`append`, `extend`, `sort`, `reverse` kabi metodlar roʻyxatni joyida oʻzgartiradi va `None` qaytaradi. `b = a.sort()` bilan saralangan roʻyxatni b ga ololmaysiz. Asl roʻyxatni saqlash kerak boʻlsa `sorted(a)` yangi roʻyxat qaytaradi.

`append(x)` bitta element, `extend(xs)` esa ketma-ketlikning elementlarini qoʻshadi. `remove(x)` qiymat boʻyicha birinchi mos elementni, `pop(i)` indeks boʻyicha elementni olib tashlaydi; `pop` oʻchirilgan qiymatni qaytaradi.''',
'a = [8, 2, 5]\nb = sorted(a)\nprint(a, b)\nnatija = a.sort()\nprint(a, natija)')
lesson('matritsa','Mustaqil satrlar yaratish',
'''Matritsa satrlardan iborat roʻyxatdir. `a[i][j]` avval i-satrni, soʻng shu satrdagi j-elementni tanlaydi. `[[0] * m] * n` n ta mustaqil satr yaratmaydi: bitta ichki roʻyxatga bir nechta murojaat hosil qiladi. Har satrni alohida yaratish kerak.''',
'a = [[0] * 3 for _ in range(2)]\na[0][1] = 7\nprint(a)',
'''Faqat birinchi satrdagi element oʻzgardi. Jadval toʻrtburchak boʻlishi talab qilinsa, har satrning uzunligi teng ekanligi ham tekshiriladi. Tashqi roʻyxatni nusxalashning oʻzi ichki satrlarni mustaqil qilmaydi.''')
lesson('massiv','List va array bir xil tushuncha emas',
'''Kitoblarda “massiv” soʻzi baʼzan indekslanadigan qiymatlar ketma-ketligining umumiy nomi sifatida ishlatiladi. Python `list` turli turdagi obyektlarni saqlay oladi. `array.array` esa belgilangan sodda turdagi qiymatlarga moʻljallangan. NumPy massivi alohida kutubxona boʻlib, koʻp oʻlchovli sonli hisoblashlarni qoʻllaydi.

Qaysi tuzilma tanlanishi maʼlumot turi va bajariladigan amallarga bogʻliq. Bitta roʻyxatni “massiv” deb atash unga avtomatik ravishda NumPy xususiyatlarini bermaydi.''')
lesson('try-except','Xatoni yashirmasdan boshqarish',
'''`try` ichiga xato berishi mumkin boʻlgan kichik amalni joylashtiring. `except` da kutiladigan xato turini ushlang. Juda keng qamrovli tutish dasturdagi haqiqiy mantiqiy xatoni ham yashirishi mumkin. Xato haqida tushunarli xabar berish yoki uni chaqiruvchiga yetkazish zarur.''',
'matn = "oʻn"\ntry:\n    son = int(matn)\nexcept ValueError:\n    print("Butun son yozuvi kerak")',
'''Bu yerda muammo satrning son yozuviga mos kelmasligidir. Xato avtomatik ravishda 0 qiymatga aylantirilmaydi: bunday almashtirish baʼzi hisoblarda notoʻgʻri maʼlumot hosil qiladi.''')
lesson('fayllar','Ochish rejimi, kodlash va saqlanish',
'''`r` mavjud faylni oʻqiydi; `w` yozish uchun ochib, mavjud mazmunni darhol tozalaydi; `a` yozuvni oxiriga qoʻshadi; `x` faqat yangi fayl yaratadi va fayl bor boʻlsa xato beradi. `+` oʻqish va yozishni birlashtiradi. Rejimni tanlash maʼlumot saqlanishiga bevosita taʼsir qiladi.

Matnli faylda `encoding="utf-8"` ni aniq berish oʻzbekcha belgilar bilan ishlashni tushunarli qiladi. Fayl kengaytmasi uning haqiqiy formatini kafolatlamaydi. Binar fayllar faqat `.bin` bilan tugashi shart emas.

`with` blok tugaganda faylni yopadi, hatto blokda istisno yuz bersa ham. `with` oʻz-oʻzidan xatoni yoʻqotmaydi. Ilovaning Python muhiti virtual fayllardan foydalanadi: namunadagi yozish kompyuteringizdagi doimiy hujjat papkasiga saqlash bilan bir xil emas.''',
'with open("qayd.txt", "w", encoding="utf-8") as f:\n    f.write("Mirae Academy\\n")\nwith open("qayd.txt", "r", encoding="utf-8") as f:\n    print(f.read().strip())',
'''Fayl kursorining joyi oʻqilgandan keyin siljiydi. Ketma-ket ikkinchi `read()` fayl oxiriga yetilgan boʻlsa boʻsh satr beradi. Qayta boshidan oʻqish uchun qayta ochish yoki mos `seek()` ishlatiladi.''')
lesson('math','Yaxlitlash, yaqinlik va maxsus qiymatlar',
'''`floor(x)` x dan katta boʻlmagan eng katta butun son; `ceil(x)` x dan kichik boʻlmagan eng kichik butun son. `trunc(x)` kasr qismini tashlaydi. `round()` teng masofali aniq yarim holatlarda juft tomonga yaxlitlaydi; float ifodalanishi tufayli oʻnlikdagi yarim ko‘rinish xotirada aynan yarim bo‘lmasligi mumkin.

`math.isclose()` sonlarning nisbiy yoki absolyut chegarada yaqinligini tekshiradi. Nol yaqinida maʼnoli `abs_tol` tanlash muhim. Ruxsat etilgan farq masalaning oʻlchov birligi va talabiga bogʻliq.''',
'import math\nprint(math.floor(-3.5), math.ceil(-3.5), math.trunc(-3.5))\nprint(round(2.5), round(3.5))\nprint(math.isclose(0.1 + 0.2, 0.3))\nprint(math.isclose(1e-12, 0.0, abs_tol=1e-9))',
'''`math.gcd()` EKUBni, `math.dist()` nuqtalar orasidagi masofani hisoblaydi. `gsd` va `distance` shu moduldagi mos funksiya nomlari emas. `math.isfinite(x)` cheksiz ham, NaN ham boʻlmagan qiymat uchun True. Chekli sonni cheksizlikka boʻlish 0.0 berishi mumkin; bu har doim NaN degani emas.''')

OVERVIEWS={
2:('Python kodi va maʼlumotni ifodalash','Avval kod yozilishi va chiqarishni, keyin nomlar, turlar va satrlarni oʻrganasiz. Maqsad — yozuv, qiymat va uning turini farqlash. Dastlab oddiy kodni satrma-satr oʻqing; funksiya va shartli namunalarning tafsilotlariga tegishli boʻlimda qaytiladi.'),
3:('Hisoblash va mantiqiy qarorlar','Bu boʻlim sonlarni hisoblash, taqqoslash va mantiqiy shart tuzishni bogʻlaydi. Qiymat berish, tenglik va obyekt aynanligi alohida amallardir. Natijaning qiymati bilan birga turini ham kuzating.'),
4:('Dastur oqimini boshqarish','Chiziqli koddan tanlov va takrorlashga oʻtamiz. Shartda qaysi tarmoq tanlanishini, siklda nima oʻzgarishini va u qachon tugashini tushuntira olish muhim. Har bir murakkab oqim kichik qadamlar bilan kuzatiladi.'),
5:('Hisoblashni funksiyalarga ajratish','Funksiya bitta aniq vazifani bajarishi uchun kirish va chiqish kelishuvi belgilanadi. Oddiy chaqiriqdan argumentlar, koʻrinish sohasi va rekursiyaga oʻtasiz. Generator va dekoratorlar asosiy funksiya tushunchasi mustahkamlangandan keyin oʻrganiladi.'),
6:('Maʼlumotga mos tuzilmani tanlash','Roʻyxat tartib va indeks uchun, toʻplam noyoblik uchun, lugʻat kalit orqali topish uchun qulay. Nusxa va umumiy obyekt farqiga alohida eʼtibor bering. Keyin matritsa, stek va navbat orqali saqlash tartibining algoritmga taʼsirini oʻrganasiz.'),
7:('Xatolik va resurslarning hayot davri','Dasturdan kutiladigan xato bilan dasturchining mantiqiy xatosini farqlashdan boshlaymiz. Kutiladigan holatlarni aniq tutish, sababni saqlash va fayl kabi resurslarni yopish ishonchli dastur asosidir.'),
8:('Holat va xulqni obyektga birlashtirish','Sinf obyektlarning tuzilishi va amallarini tavsiflaydi; har bir obyekt oʻz holatiga ega boʻlishi mumkin. Avval oddiy obyekt va self, soʻng vorislik, polimorfizm va maxsus metodlar oʻrganiladi. Har masalaga sinf kerak emas: tanlov modelni tushunarli qilishi lozim.'),
9:('Kodni modul va paketlarga ajratish','Modul kodni alohida nomlar sohasiga ajratadi. Import, bajarilish nuqtasi va papka tuzilishi birgalikda oʻrganiladi. Oddiy nomlarni tartibli saqlash keyingi kutubxonalar bilan ishlashni yengillashtiradi.'),
10:('Standart kutubxonani vazifa boʻyicha oʻrganish','Bu boʻlimda fayl va formatlar, sana-vaqt, sonli hisoblash hamda yordamchi modullar guruhlangan. Har modulni yodlash oʻrniga kiruvchi maʼlumot, qaytadigan natija va xatolik shartlarini oʻqing. Tizimga yoki tarmoqqa bogʻliq namunalar bilan ilovada bajariladigan namunalarni farqlang.')}

def apply(sections):
    found=set()
    for sec in sections:
        if sec['num'] in OVERVIEWS:
            title,text=OVERVIEWS[sec['num']]
            sec['short']=title
            first=sec['topics'][0]
            first['body']=f'## Boʻlim yoʻnalishi\n{text}\n\n'+first['body']
        for t in sec['topics']:
            if t['slug'] in UPDATES:
                t['body']+=UPDATES[t['slug']]
                t['mins']+=4
                found.add(t['slug'])
    assert found==set(UPDATES),set(UPDATES)-found
