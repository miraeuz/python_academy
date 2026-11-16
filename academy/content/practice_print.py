"""Print labs with ready-made input and independently specified output templates."""
from html import escape
TASKS = []

def lab(title, fields, prompt, code, layout, samples):
    names = fields.split()
    reader = ''.join(f'{name} = input()\n' for name in names)
    cases = []
    for row in samples:
        values = dict(zip(names, row, strict=True))
        cases.append(dict(stdin='\n'.join(row)+'\n', expect=layout.format_map(values)+'\n'))
    number=len(TASKS)+1
    TASKS.append(dict(id=f'practice30-2.2-p{number:02}',topic='2.2',kind='prog',
        collection='practice30',lv=1+(number-1)//10,title=title,
        prompt=escape('Kirishdagi har bir qiymat alohida qatorda beriladi: '+', '.join(names)+'. '+prompt),
        starter=reader+'# Natijani print() bilan chiqaring.\n',solution=reader+code+'\n',
        hint=None,files=[],tests=cases))

def rows(*lines):
    return [line.split('|') for line in lines]

people=rows('Ali|Karimov','Gul|Li','Oʻtkir|Aliyev','Nur Ali|Kim')
place=rows('Toshkent|Samarqand','A|B','Eski shahar|Markaz','Park|Park')
codes=rows('A|007','B2|0','X|42','AA|001')
three=rows('01|02|2026','31|12|1999','09|11|2000','10|01|2030')
goods=rows('Non|2|4000','Oq qogʻoz|10|1500','Sut|1|9000','Qalam|0|500')
lab('Eʼlonlar taxtasidagi ism','ism','Ismni aynan bitta qatorda chiqaring.','print(ism)','{ism}',rows('Ali','Nur Ali','Oʻtkir','Boʻri'))
lab('Chiqish formati — Familiya oldinda','ism familiya','Familiyani, keyin ismni bitta boʻshliq bilan chiqaring.','print(familiya, ism)','{familiya} {ism}',people)
lab('Bekatlarning ikki satri','boshi oxiri','Boshlanish va oxirgi bekatni alohida satrlarda yozing.','print(boshi)\nprint(oxiri)','{boshi}\n{oxiri}',place)
lab('Sinfdagi javon kodi','qator raqam','Qator va raqamni tiresiz, boʻshliqsiz tutashtiring. Boshlangʻich nollar saqlansin.','print(qator, raqam, sep="")','{qator}{raqam}',codes)
lab('Navbat raqami yorligʻi','raqam','Navbat soʻzi va raqamni bitta boʻshliq bilan chiqaring.','print("Navbat", raqam)','Navbat {raqam}',rows('001','0','17','100'))
lab('Radio chaqiruvi','belgi','Bir qatorda chaqiruv belgisini ikki marta, oʻrtada bitta boʻshliq bilan yozing.','print(belgi, belgi)','{belgi} {belgi}',rows('Qabul','A1','Ovoz','Mirae'))
lab('Sana nuqtalari','kun oy yil','Sanani kun.oy.yil shaklida yozing. Raqamlarning asl yozilishi saqlansin.','print(kun, oy, yil, sep=".")','{kun}.{oy}.{yil}',three)
lab('Ikki tomonlama yoʻnalish','boshi oxiri','Bekatlarni bitta qatorda ikki tomonli strelka bilan yozing. Strelka <-> ikki tomondan bittadan boʻshliq bilan ajratilsin.','print(boshi, oxiri, sep=" <-> ")','{boshi} <-> {oxiri}',place)
lab('Tablodagi daraja','harorat','Haroratdan soʻng boʻshliqsiz °C belgisini chiqaring.','print(harorat, "°C", sep="")','{harorat}°C',rows('-5','0','18','+2'))
lab('Ovozli xabar boshi','ism','Birinchi qatorda XABAR, keyingi qatorda ism chiqsin.','print("XABAR")\nprint(ism)','XABAR\n{ism}',rows('Ali','Dilnoza','Z','Kim'))
lab('Vaqtni bir satrga yigʻish','soat daqiqa soniya','Uch qiymatni ikki nuqta bilan ulang. Hech qanday qoʻshimcha boʻshliq boʻlmasin.','print(soat, daqiqa, soniya, sep=":")','{soat}:{daqiqa}:{soniya}',rows('00|00|01','23|59|59','08|07|06','12|30|00'))
lab('Ikki boʻlimli eʼlon','sarlavha xabar','Sarlavha va xabar orasida aynan bitta boʻsh qator qoldiring.','print(sarlavha)\nprint()\nprint(xabar)','{sarlavha}\n\n{xabar}',place)
lab('Qavsli koordinata','x y','Nuqtani (x, y) shaklida chiqaring. Verguldan keyin bitta boʻshliq kerak.','print("(", x, ", ", y, ")", sep="")','({x}, {y})',rows('0|0','-2|3','12|-1','5|10'))
lab('Natija satrida hisob','uy mehmon','Hisobni uy:mehmon shaklida, undan keyin bir boʻshliq va YAKUN yozuvi bilan chiqaring.','print(uy, mehmon, sep=":", end=" ")\nprint("YAKUN")','{uy}:{mehmon} YAKUN',rows('2|1','0|0','10|3','1|4'))
lab('Iqtibos kartasi','matn muallif','Birinchi qatorda matnni « va » orasiga oling. Ikkinchi qatorda tire, boʻshliq va muallif ismini yozing.','print("«", matn, "»", sep="")\nprint("-", muallif)','«{matn}»\n- {muallif}',rows('Bilim kuch|Ali','Izlan|Gul','Yana urin|Kim','Salom|A'))
lab('Raqamli katalog yoʻli','bolim javon kod','Yoʻl boshida /, keyin uch qiymat orasida / yozing. Oxiriga / qoʻshmang.','print("", bolim, javon, kod, sep="/")','/{bolim}/{javon}/{kod}',rows('IT|A|007','Til|B|0','Math|12|3','A|A|A'))
lab('Ulushning yozilishi','qism jami','qism/jami yozuvidan keyin yangi qatorda dona soʻzini chiqaring. Qiymatlar matn sifatida beriladi.','print(qism, jami, sep="/")\nprint("dona")','{qism}/{jami}\ndona',rows('2|5','0|10','7|7','01|12'))
lab('Avtobus tablosi','raqam bekat','Birinchi qiymatni kvadrat qavsga oling. Yopuvchi qavsdan keyin boʻshliq va bekat nomini chiqaring.','print("[", raqam, "]", sep="", end=" ")\nprint(bekat)','[{raqam}] {bekat}',rows('07|Markaz','1|Park','12|Eski shahar','0|A'))
lab('Tahrir belgisi','eski yangi','Birinchi qator boshiga minus va boʻshliq, ikkinchisiga plyus va boʻshliq qoʻyib eski va yangi matnni yozing.','print("-", eski)\nprint("+", yangi)','- {eski}\n+ {yangi}',place)
lab('Arxiv faylining nomi','nom yil tur','nom_yil.tur shaklidagi fayl nomini chiqaring.','print(nom, yil, sep="_", end=".")\nprint(tur)','{nom}_{yil}.{tur}',rows('Dars|2026|pdf','A|01|txt','Hisobot|2025|csv','X|0|py'))
lab('Kassa chekini yigʻish','nom dona narx','Birinchi qatorda CHEK, ikkinchisida mahsulot nomi, uchinchisida dona x narx, oxirida TAMOM chiqsin. x ikki tomondan boʻshliq bilan ajratilsin.','print("CHEK")\nprint(nom)\nprint(dona, "x", narx)\nprint("TAMOM")','CHEK\n{nom}\n{dona} x {narx}\nTAMOM',goods)
lab('Taqvimda ikki format','kun oy yil','Sanani avval yil-oy-kun, keyingi qatorda esa kun/oy/yil shaklida yozing.','print(yil, oy, kun, sep="-")\nprint(kun, oy, yil, sep="/")','{yil}-{oy}-{kun}\n{kun}/{oy}/{yil}',three)
lab('Elektron xat oynasi','kimga mavzu matn','Kimga: va Mavzu: yorliqlarini qiymatlari bilan alohida satrlarda yozing. Har ikki nuqtadan keyin bitta boʻshliq. Soʻng boʻsh qator va xat matni chiqsin.','print("Kimga:", kimga)\nprint("Mavzu:", mavzu)\nprint()\nprint(matn)','Kimga: {kimga}\nMavzu: {mavzu}\n\n{matn}',rows('Ali|Dars|Keling','IT|Reja|Bugun','A|B|C','Gul|Xat|Yangi xabar'))
lab('Turnir jadvali qatori','ism ball orin','Avval Ism, Ball va Oʻrin sarlavhalarini, soʻng qiymatlarni ikkinchi qatorda yozing. Har qatordagi ustunlar bitta tab belgisi bilan ajratilsin.','print("Ism", "Ball", "Oʻrin", sep="\\t")\nprint(ism, ball, orin, sep="\\t")','Ism\tBall\tOʻrin\n{ism}\t{ball}\t{orin}',rows('Ali|9|2','Nur Ali|10|1','X|0|8','Gul|07|3'))
lab('Borish va qaytish bileti','boshi oxiri','BORISH va QAYTISH satrlarining har birida ikki nuqta va boʻshliqdan keyin tegishli yoʻnalishni yozing. Bekatlar orasiga boʻshliqli -> qoʻying.','print("BORISH:", end=" ")\nprint(boshi, oxiri, sep=" -> ")\nprint("QAYTISH:", end=" ")\nprint(oxiri, boshi, sep=" -> ")','BORISH: {boshi} -> {oxiri}\nQAYTISH: {oxiri} -> {boshi}',place)
lab('Ombor shtrix yorligʻi','kod dona narx','Birinchi qator #kod, ikkinchi qator dona@narx, uchinchi qator yana #kod boʻlsin. Belgilar qiymatlarga tutash yozilsin.','print("#", kod, sep="")\nprint(dona, narx, sep="@")\nprint("#", kod, sep="")','#{kod}\n{dona}@{narx}\n#{kod}',goods)
lab('Manzil oynachasi','ism shahar uy','Ismni birinchi qatorda chiqaring. Ikkinchi qatorda shahar, vergul va boʻshliqdan keyin uy soʻzi, boʻshliq va uy raqami yozilsin.','print(ism)\nprint(shahar, end=", ")\nprint("uy", uy)','{ism}\n{shahar}, uy {uy}',rows('Ali|Buxoro|7','Gul|Qoʻqon|01','Nur Ali|Toshkent|12A','X|Park|0'))
lab('Kod namunasi ekranda','matn','Birinchi qatorda aynan print("matn") koʻrinishidagi kodni, ikkinchi qatorda matnning oʻzini chiqaring. Kiritilgan matnda qoʻshtirnoq boʻlmaydi.',"""print('print("', matn, '")', sep="")\nprint(matn)""",'print("{matn}")\n{matn}',rows('Salom','Nur Ali','007','Oʻzbek'))
lab('Sahna replikalari','ism gap javob','Ism va ikki nuqtadan keyin boʻshliq bilan gapni yozing. Bir boʻsh satrdan keyin Javob: va boʻshliq bilan javobni chiqaring.','print(ism, end=": ")\nprint(gap)\nprint()\nprint("Javob:", javob)','{ism}: {gap}\n\nJavob: {javob}',rows('Ali|Salom|Salom','Gul|Tayyormi?|Ha','A|B|C','Nur Ali|Bugunmi?|Ertaga'))
lab('Joʻnatma taloni','kod manzil vazn','Talonda birinchi qator === kod ===, ikkinchisi Manzil: manzil boʻlsin. Bitta boʻsh qatordan keyin vazn va kg tutash yozilsin. Oxirida [kod] alohida chiqsin.','print("===", kod, "===")\nprint("Manzil:", manzil)\nprint()\nprint(vazn, "kg", sep="")\nprint("[", kod, "]", sep="")','=== {kod} ===\nManzil: {manzil}\n\n{vazn}kg\n[{kod}]',rows('007|Toshkent|2','X|Eski shahar|0','A1|Buxoro|12','00|Park|3'))
