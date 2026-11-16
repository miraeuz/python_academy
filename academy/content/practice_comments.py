"""2.3: repair executable snippets by editing comment boundaries."""
from html import escape

TASKS = []
def lab(title, goal, source, samples, layout):
    # Markers identify a line to disable (-), restore (+), or an inline comment (|).
    reader = 'a = input()\nb = input()\n'
    starter = solution = reader
    for line in source.splitlines():
        mark, code = line[0], line[1:]
        if mark == '|':
            before, after = code.split('¦')
            starter += before + ' ' + after + '\n'
            solution += before + '  # ' + after + '\n'
        else:
            starter += ('# ' if mark=='+' else '') + code + '\n'
            solution += ('# ' if mark=='-' else '') + code + '\n'
    i=len(TASKS)+1
    TASKS.append(dict(id=f'practice30-2.3-c{i:02}',topic='2.3',kind='prog',collection='practice30',
        title=title,lv=1+(i-1)//10,starter=starter,solution=solution,hint=None,files=[],
        prompt=escape('a va b ikki alohida qatorda beriladi. '+goal+' Boshlangʻich kodda izoh belgilarini qoʻshing yoki olib tashlang.'),
        tests=[dict(stdin=a+'\n'+b+'\n',expect=layout.format(a=a,b=b)+'\n') for a,b in samples]))
names=[('Ali','IT'),('Gul','A'),('Nur Ali','B2'),('Z','01')]
codes=[('007','3'),('A1','0'),('00','10'),('#4','2')]
places=[('Park','Markaz'),('A','B'),('Eski shahar','Bogʻ'),('X','X')]
def add(title,goal,lines,layout,samples=names):
    lab(title,goal,lines.replace('~','\n'),samples,layout)

add('Dasturchining eslatmasi','Ekranga faqat ism chiqsin. Birinchi tushuntirish satrini izohga aylantiring.','-Bu yerda ism chiqariladi~=print(a)','{a}')
add('Guruhni qayta yoqish','Guruh kodi b chiqishi uchun vaqtincha oʻchirilgan buyruqni tiklang.','+print(b)','{b}')
add('Sinov xabarini yashirish','Sinov xabarini oʻchirib, ism va guruhni bitta qatorda saqlang.','-print("SINOV")~=print(a,b)','{a} {b}')
add('Qator oxiriga tushuntirish','Qavsdan keyingi soʻzlarni izohga aylantiring. Natija ikki qiymatdan tuzilgan kod boʻlsin.','|print(a,b,sep="-")¦qator va joy kodi','{a}-{b}',codes)
add('Heshtegni saqlash','Qiymat oldidan # belgisi chiqsin. Buyruq ichidagi belgini saqlab, butun buyruqni tiklang.','+print("#",a,sep="")','#{a}',codes)
add('Bekatdagi ovozsiz qayd','Yoʻnalishning ikkala bekati alohida qatorda chiqsin. Oradagi xizmat eslatmasini izohlang.','=print(a)~-Keyingi satr oxirgi bekat~=print(b)','{a}\n{b}',places)
add('Mashgʻulot mazmuni','Dars qaydining ikkala tushuntirish qatorini izohlang. Ekranda Dars: va guruh boʻlsin.','-Oʻqituvchi uchun qayd~-Bugungi guruh tanlangan~=print("Dars:",b)','Dars: {b}')
add('Ismni niqoblamang','Beyjikda MEHMON oʻrniga kiritilgan ism chiqsin. Sinov qiymatini beruvchi satrni oʻchiring.','-a="MEHMON"~=print(a)','{a}')
add('Raqam oldidagi belgi','Birinchi qatorda #b, keyingi qatorda a chiqsin. Funksiya chaqiruvini tiklang.','+print("#",b,sep="")~=print(a)','#{b}\n{a}',codes)
add('Sarlavhasiz eʼlon','Faqat ikki bekat orasidagi strelkali yoʻnalish chiqsin. Xizmat sarlavhasini izohlang.','-print("Yoʻnalish tekshiruvi")~=print(a,b,sep=" -> ")','{a} -> {b}',places)
add('Chekdagi haqiqiy yorliq','Sinov yorligʻi oʻrniga KOD: va haqiqiy a qiymatini chiqaring.','-print("KOD: TEST")~+print("KOD:",a)','KOD: {a}',codes)
add('Ikki panjara chegarasi','a#b chiqsin. Qoʻshtirnoq ichidagi panjara ajratkich, undan keyingi tushuntirish esa izoh boʻlsin.','|print(a,b,sep="#")¦maydonlar chegarasi','{a}#{b}',codes)
add('Buyruq va shaxsiy qayd','Avval ism, keyin guruh chiqsin. Izohga olingan ikkinchi buyruqni tiklang va shaxsiy qaydni oʻchiring.','=print(a)~-print("Ertaga tekshiraman")~+print(b)','{a}\n{b}')
add('Boʻsh satrni tiklash','Ikki bekat orasida aynan bitta boʻsh qator boʻlsin. Vaqtincha oʻchirilgan satr ajratgichini tiklang.','=print(a)~+print()~=print(b)','{a}\n\n{b}',places)
add('Takroriy kirishni toʻxtatish','Ikkala qiymat tayyor oʻqilgan. Eski uchinchi oʻqishni izohlang, soʻng b va a chiqsin.','-a=input()~=print(b,a)','{b} {a}',places)
add('Manzil kodi uchun izoh','Kvadrat qavs ichida a chiqsin. Yopuvchi qavsdan keyingi tushuntirish va eski chiqarish qatori izoh boʻlsin.','|print("[",a,"]",sep="")¦manzil kodi~-print(b)','[{a}]',codes)
add('Boshlangʻich nolni asrash','Katalogga a qiymati aynan yozilsin. Eski sinov kodi bilan almashtirishni va ortiqcha yorliqni oʻchiring.','-a="0"~-print("NAMUNA")~=print(a)','{a}',codes)
add('Faqat qaytish reysi','Borish yoʻnalishini vaqtincha oʻchirib, qaytish yoʻnalishini tiklang.','-print(a,b,sep=" -> ")~+print(b,a,sep=" -> ")','{b} -> {a}',places)
add('Buyurtmani bir satrda chiqarish','a:b bitta qatorda chiqsin. Ajratkichni yozuvchi satrni tiklang, kuzatuv xabarini oʻchiring.','=print(a,end="")~+print(":",end="")~-print("LOG")~=print(b)','{a}:{b}',codes)
add('Haqiqiy izoh va bosma izoh','Birinchi satrda aynan # Izoh, ikkinchisida ism chiqsin. Dasturchi uchun yozilgan koʻrsatma ekranga chiqmasin.','-Faqat sarlavha va ism kerak~+print("# Izoh")~=print(a)','# Izoh\n{a}')
add('Oʻqish tartibini tiklash','a va b ni almashmasdan a/b chiqaring. Sinov uchun qiymatlarni almashtiruvchi ikki qatorni izohlang, asosiy buyruqni tiklang.','-a="A"~-b="B"~+print(a,b,sep="/")','{a}/{b}',codes)
add('Hash bilan boshlanuvchi manzil','Birinchi qatorda #a, soʻng boʻsh satr va b chiqsin. Panjarani matnda saqlab, qator oxiri izohini va boʻsh qatorni tiklang.','|print("#",a,sep="")¦birinchi bekat~+print()~=print(b)','#{a}\n\n{b}',places)
add('Matn ichidagi dastur','Ekranda print("a") koʻrinishidagi kod, keyingi qatorda b chiqsin. a oʻrnida kirishdagi qiymat boʻlsin. Eski sinovni oʻchiring.',"""-print(a)~+print('print("',a,'")',sep="")~|print(b)¦ikkinchi natija""",'print("{a}")\n{b}')
add('Qoʻshma yorliq bosqichlari','Bitta qatorda [a]#b chiqsin. Uch bosqich orasiga yangi satr qoʻshadigan diagnostikani oʻchiring va zarur qismlarni tiklang.','+print("[",a,"]",sep="",end="")~-print("tayyor")~+print("#",end="")~=print(b)','[{a}]#{b}',codes)
add('Joʻnatishdan oldingi nusxa','a joʻnatuvchi, b qabul qiluvchi. Kimdan: a va Kimga: b alohida qatorda chiqsin. Eski nusxadagi notoʻgʻri yoʻnalishni izohlang.','-print("Kimdan:",b)~+print("Kimdan:",a)~-print("Kimga:",a)~+print("Kimga:",b)','Kimdan: {a}\nKimga: {b}',places)
add('Izohli koʻp qatorli chaqiruv','Koʻp qatorda yozilgan print bitta a-b qiymatini chiqarsin. Qavs ichidagi tushuntirish izoh boʻlsin va ajratkich argumenti tiklansin.','=print(~=    a,~|    b,¦ikkinchi maydon~+    sep="-"~=)','{a}-{b}',codes)
add('Bir satrdagi eski tekshiruv','Natija ism, soʻng guruh boʻlsin. Birinchi print dan keyingi nuqtali vergul va sinov buyrugʻini bitta izohga aylantiring. Guruh chiqarishni tiklang.','|print(a)¦; print("DEBUG")~+print(b)','{a}\n{b}')
add('Maketdagi ikki ajratkich','a##b va keyingi qatorda TAMOM chiqsin. Qoʻshtirnoq ichidagi ikkala panjarani saqlang. Kuzatuv buyrugʻini oʻchirib, yakuniy satrni tiklang.','|print(a,b,sep="##")¦ikkita belgi~-print("KUZATUV",a,b)~+print("TAMOM")','{a}##{b}\nTAMOM',codes)
add('Dars kartasining toza nusxasi','Birinchi satrda # DARS, keyin ism va guruh ikki satrda, oxirida # TAMOM chiqsin. Dasturchi qaydlari konsolga yozilmasin.','+print("# DARS")~-print("qoralama")~=print(a)~|print(b)¦guruh nomi~+print("# TAMOM")','# DARS\n{a}\n{b}\n# TAMOM')
add('Arxiv yorligʻini nashr qilish','Birinchi qatorda #a/b, keyin bitta boʻsh qator va [b] chiqsin. Sinov qiymatini oʻchiring, izoh chegaralarini va faol buyruqlarni tiklang.','-b="TEST"~|print("#",a,sep="",end="/")¦kod boshi~+print(b)~+print()~-print("nusxa")~=print("[",b,"]",sep="")','#{a}/{b}\n\n[{b}]',codes)
