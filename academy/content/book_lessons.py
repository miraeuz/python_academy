"""Additional theory chapters from the books' missing curriculum areas.
Not an exercise bank. Existing topic IDs and exam pools are deliberately untouched.
"""
import json,pathlib,ast
from build import parse_lesson,errors
ROOT=pathlib.Path(__file__).resolve().parents[1]
LESSONS=[]
def add(id,group,title,prereq,source,body):
 blocks=parse_lesson(body,id)
 for b in blocks:
  if b['t']=='code' and b['lang'] in ('py','python'):ast.parse(b['code'])
 LESSONS.append(dict(id=id,group=group,title=title,prereq=prereq,source=source,blocks=blocks,slug=id,short=prereq,mins=15,level=1,ex=[]))
add('book-algorithm','Dasturlashga kirish','Algoritm, model va blok-sxema','Oldingi bilim talab qilinmaydi.','Axatov–Nazarov, PDF 8–15-betlar.',r'''
Algoritm koddan oldin tuziladigan yechim tartibidir. Model masalaning muhim qiymatlari va ular orasidagi bogʻlanishni ifodalaydi. Dastur esa model va algoritmni kompyuter bajaradigan shaklda yozadi. Bu uchalasini bir-biridan farqlash murakkab vazifani kichik qismlarga ajratishni osonlashtiradi.
## Kirish, shart va chiqish
Xarid hisobida kirish — narx va dona; cheklov — ikkalasi manfiy emas; chiqish — toʻlov summasi. Shu kelishuv aniq boʻlmasa, masalan qaytarilgan tovar yoki chegirma qanday hisoblanishi noaniq qoladi. Har algoritmning qoʻllanish doirasini oldindan belgilang.
## Uch asosiy tuzilma
- Chiziqli: amallar ketma-ket bajariladi.
- Tarmoqlanuvchi: shartga qarab yoʻl tanlanadi.
- Takrorlanuvchi: bir amal guruhi qayta bajariladi.
## Blok-sxema va psevdokod
Oval — boshlash yoki tugatish; parallelogramm — maʼlumot kiritish yoki chiqarish; toʻrtburchak — hisoblash; romb — shart. Yoʻnalish strelkalari bajarilish ketma-ketligini bildiradi. Psevdokod esa xuddi shu fikrni qatʼiy Python sintaksisisiz matnda ifodalaydi.
```text
Boshlash
Narx va dona qiymatini olish
Summani narx × dona orqali hisoblash
Summani chiqarish
Tugatish
```
## Algoritmning sifat belgilari
Qadamlar ijrochi uchun tushunarli va aniq, ruxsat etilgan kirishlarda yechim toʻgʻri, jarayon esa kutilgan natijaga olib keladigan boʻlsin. Diskretlilik — jarayonni qadamlarga ajratish; tugash — chekli vaqtda yakunlanish. Ularni bir tushuncha deb qabul qilmang.
> Keyingi bogʻlanish: 2.1 sintaksis, 3.1 arifmetika, 4-boʻlim shart va sikllar.
''')
add('book-environment','Dasturlashga kirish','IDLE, terminal va .py fayl','2.1 sintaksis, 2.2 print().','Axatov–Nazarov 23–29; Mengliyev va boshqalar 8–16.',r'''
Python muhiti kodni yozish vositasi va uni bajaruvchi interpretatordan iborat. Muharrir matnni saqlaydi; interpretator esa kodni bajaradi. IDLE muharrir va interaktiv oynani birga taqdim etadi. Terminal operatsion tizim buyruqlarini qabul qiladi: uni Python ichidagi oynadan farqlang.
## Interaktiv va faylli bajarish
Interaktiv oynada `>>>` dan keyin yozilgan ifodaning qiymati koʻrinadi. `.py` faylda esa qiymatni koʻrish uchun `print()` kerak. `>>>` belgilarini faylga yozmang. Saqlangan fayldagi dastur qayta ochilganda yana bajarilishi mumkin.
```py
kurs = "Python"
print("Mirae Academy:", kurs)
```
## Ishga tushirish tartibi
1) Python 3 muhiti mavjudligini tekshiring. 2) `salom.py` faylini yarating. 3) Kodni saqlang. 4) Terminalni shu papkada ochib, faylni interpretatorga bering.
```text
python --version
python salom.py
```
Baʼzi tizimlarda buyruq `python3`, Windows’da `py` boʻlishi mumkin. Muhitga qarab mos buyruqni tanlang. Faylingizni `random.py`, `tkinter.py` yoki `math.py` deb nomlash shu kutubxona importini yashirishi mumkin.
## Ilova va mahalliy Python
Bu ilovadagi Python alohida, brauzer texnologiyasidagi muhitda ishlaydi. Tkinter kabi mahalliy oynalar yoki terminal paket boshqaruvi uchun kompyuterga oʻrnatilgan Python kerak. Bir muhitga oʻrnatilgan paket ikkinchisida avtomatik mavjud boʻlmaydi.
''')
add('book-input','Dasturlashga kirish','Kiritish-chiqarish va maʼlumot formati','2.2 print(), 2.8 turlarni oʻzgartirish.','Aripov–Otahanov 12–17; Mengliyev va boshqalar 15–16.',r'''
Dastur bilan foydalanuvchi orasidagi kelishuv kirish va chiqish formatidir. Qaysi qatorda nima kelishi, sonlar qanday ajratilishi va natija qanday chiqarilishi aniq boʻlishi kerak. Hisoblash toʻgʻri boʻlsa ham, notoʻgʻri format boshqa dastur uchun tushunarsiz boʻlishi mumkin.
## Bitta input — bitta satr
`input()` bitta satrni oʻqib, oxiridagi yangi qator belgisini olib tashlaydi. Boshqa boʻshliqlar avtomatik olib tashlanmaydi. Raqam koʻrinishidagi natija ham avval satrdir.
```py input=2500|4
narx = int(input())
dona = int(input())
print(narx * dona)
```
Bu namuna ikki alohida qator kutadi. `2500 4` bir qatorda kelsa, bitta `int()` uni bitta butun songa aylantira olmaydi. Bir qatordagi bir nechta qiymatni ajratish satr metodlari va roʻyxatlar oʻrganilgach bajariladi.
## Natija aniqligi va taqdimoti
Kasrli son matnini `float()` ga oʻgiring. Ekrandagi kasr xonalari `f-satr` orqali boshqariladi. Bu faqat yozuvni oʻzgartiradi, hisoblash usulini emas.
```py
qiymat = 7 / 4
print(f"{qiymat:.2f}")
```
> Muharrirdagi kirish maydoniga har bir kutiladigan input uchun alohida satr yoziladi. Baholanadigan masalada talab qilinmagan “Javob:” kabi matn chiqarilmaydi.
''')
add('book-turtle','Turtle grafikasi','Turtle: koordinata, yoʻnalish va qalam','4.4 for, 9.1 import. Mahalliy Python va Tk kerak.','Aripov–Otahanov 154–160.',r'''
Turtle chizmani harakatlar ketma-ketligi orqali hosil qiladi. Uning holati joylashuv, yoʻnalish, qalam holati va rangni oʻz ichiga oladi. Standart holatda markaz (0,0), boshlangʻich yoʻnalish oʻngga. `forward()` yoʻnalish boʻyicha yuradi; `left()` va `right()` buradi.
## Qalam va yoʻl
`penup()` qalamni koʻtaradi: harakatda chiziq chizilmaydi. `pendown()` qalamni tushiradi: harakat chiziq qoldiradi. Kitobdagi ayrim jadval satrlarida bu ikki izoh oʻrin almashgan; amalda shu taʼrifga amal qiling.
```py norun
import turtle
oyna = turtle.Screen()
oyna.title("Mirae — Turtle")
qalam = turtle.Turtle()
qalam.pencolor("purple")
qalam.pensize(3)
qalam.penup()
qalam.goto(-60, -60)
qalam.pendown()
for _ in range(4):
    qalam.forward(120)
    qalam.left(90)
turtle.done()
```
## Kodning ishlashi
Qalam avval boshlangʻich nuqtaga chiziqsiz boradi. Keyin toʻrtta bir xil tomon va toʻrtta 90 darajali burilish kvadratni yopadi. `done()` oynaning hodisalar siklini davom ettiradi.
!> Namuna mahalliy Python’da bajariladi. Ilovaning Pyodide muharriri Tk oynasini ochmaydi; shu sababli bu yerda bajarish tugmasi berilmagan.
''')
add('book-turtle-shapes','Turtle grafikasi','Koʻpburchak, aylana va toʻldirish','Turtle asoslari va for sikli.','Aripov–Otahanov 155–163.',r'''
Muntazam n-burchakni chizishda tashqi burilish 360/n daraja boʻladi. Bu ichki burchak emas. Har bir tomon chizilib, qalam tashqi burchakka burilganda jami burilish 360 darajani tashkil qiladi.
```py norun
import turtle
q = turtle.Turtle()
q.color("purple", "lavender")
q.begin_fill()
for _ in range(6):
    q.forward(65)
    q.left(60)
q.end_fill()
turtle.done()
```
## Aylana va yoy
`circle(r)` joriy yoʻnalishning chap tomonidagi markaz atrofida aylana chizadi; markaz har doim joriy nuqtaning oʻzi emas. `circle(r, extent)` faqat berilgan burchakli yoyni chizadi. Manfiy radius aylanish tomonini oʻzgartiradi.
## Holatni anglash
`goto(x,y)` koordinataga boradi; `setheading(a)` mutlaq yoʻnalishni oʻrnatadi. `clear()` chizmalarni oʻchiradi, ammo qalam holatini toʻliq boshlangʻichga qaytarmaydi. `reset()` chizmani va qalam holatini tiklaydi. `undo()` bir oldingi qaytariladigan amalni bekor qiladi; uni n argumentli buyruq deb qabul qilmang.
''')
add('book-tkinter','Tkinter interfeysi','Oyna, vidjet va hodisalar sikli','5.1 funksiyalar, 8.1 obyektlar, 9.1 import.','Aripov–Otahanov 163–168.',r'''
GUI dasturida bajarilish faqat yuqoridan pastga bir marta oʻqish bilan tugamaydi. Oyna foydalanuvchi hodisalarini — bosish, yozish, yopish — kutadi va mos funksiyalarni chaqiradi. `mainloop()` har safar yangi oyna yaratmaydi; mavjud interfeys hodisalarini qayta ishlaydi.
```py norun
import tkinter as tk
from tkinter import ttk
root = tk.Tk()
root.title("Mirae Academy")
root.geometry("520x280")
label = ttk.Label(root, text="Boshlash uchun tugmani bosing")
label.pack(padx=24, pady=24)
def salom():
    label.config(text="Xush kelibsiz!")
ttk.Button(root, text="Boshlash", command=salom).pack()
root.mainloop()
```
## Funksiya nomini uzatish
`command=salom` funksiyani keyin chaqirish uchun uzatadi. `command=salom()` esa funksiyani vidjet yaratilayotgan paytda bajarib yuboradi. Bu boshlovchilarda koʻp uchraydigan farq.
## Joylashtirish va oʻlcham
`pack`, `grid` va `place` vidjet joylashuvini boshqaradi. Bir ota-konteynerdagi vidjetlar uchun `pack` va `grid` ni aralashtirmang; turli Frame ichida alohida usul tanlash mumkin. Oyna 400×250 bilan cheklanmagan. Moslashuvchan joylashuv uchun qator va ustun ogʻirliklari ishlatiladi.
!> Bu va keyingi Tkinter namunalari mahalliy Python/Tk muhitiga moʻljallangan.
''')
add('book-tk-form','Tkinter interfeysi','Entry, tanlash vidjetlari va tekshirish','Tkinter asoslari, try/except.','Aripov–Otahanov 166–175.',r'''
`Entry` bir qatorli matn kiritadi. `StringVar`, `IntVar`, `BooleanVar` Tk holatini saqlovchi obyektlardir; qiymat `get()` bilan olinadi va `set()` bilan oʻzgartiriladi. Vidjetdan olingan matn hisoblashdan oldin tekshirilishi kerak.
```py norun
import tkinter as tk
from tkinter import ttk
root = tk.Tk()
root.title("Xarid narxi")
matn = tk.StringVar()
natija = tk.StringVar(value="Narxni kiriting")
ttk.Entry(root, textvariable=matn).grid(row=0, column=0, padx=16, pady=16)
def hisobla():
    try:
        narx = int(matn.get())
        if narx < 0:
            raise ValueError("Manfiy narx")
    except ValueError:
        natija.set("Manfiy bo‘lmagan butun son kerak")
    else:
        natija.set(f"Ikki dona: {narx * 2} soʻm")
ttk.Button(root, text="Hisoblash", command=hisobla).grid(row=1, column=0)
ttk.Label(root, textvariable=natija).grid(row=2, column=0, padx=16, pady=16)
root.mainloop()
```
## Qaysi tanlash elementi mos?
- Checkbutton — bir-biridan mustaqil belgilashlar; har birining alohida holati boʻlishi mumkin.
- Radiobutton — bitta umumiy oʻzgaruvchi va turli value orqali bir guruhdan bitta tanlov.
- Combobox — roʻyxatdan tanlash; get() tanlangan matnni, current() esa indeksni beradi.
- Spinbox — diapazondan qiymat; yozib kiritish ham mumkin boʻlsa, baribir tekshirish kerak.
## Muloqot oynalari
`messagebox.showinfo()` axborot, `askyesno()` tasdiq uchun ishlatiladi. `askyesnocancel()` True, False yoki None qaytarishi mumkin; bekor qilishni rad etish bilan aralashtirmang.
''')
add('book-tk-progress','Tkinter interfeysi','Text, Progressbar va javob beradigan interfeys','Tkinter, funksiyalar va holat.','Aripov–Otahanov 172–180.',r'''
`Text` koʻp qatorli yozuv uchun, `ScrolledText` esa aylantirish paneli bilan matn kiritish uchun qulay. Matn `get("1.0", "end-1c")` orqali yakuniy xizmat yangi qatorisiz olinadi. `Progressbar` jarayon holatini koʻrsatadi, lekin uning qiymatini dastur yangilashi kerak.
## Hodisalar siklini band qilmang
Tugma funksiyasida uzoq sikl yoki `time.sleep()` bajarilsa oyna muzlab qolishi mumkin. Kichik ishlarni `after()` bilan rejalashtirish hodisalarga javob berishga imkon beradi. Bu ogʻir hisoblashni tezlashtirmaydi; katta ish uchun alohida worker va xavfsiz natija uzatish kerak.
```py norun
import tkinter as tk
from tkinter import ttk
root = tk.Tk()
bar = ttk.Progressbar(root, maximum=100, mode="determinate")
bar.pack(fill="x", padx=24, pady=24)
def qadam():
    bar["value"] += 5
    if bar["value"] < 100:
        root.after(100, qadam)
root.after(100, qadam)
root.mainloop()
```
Bu o‘quv namunasida qiymat vaqt boʻyicha oshadi; haqiqiy yuklab olish foizi emas. Jami ish hajmi nomaʼlum boʻlsa indeterminate rejim ishlatiladi. Tasdiqlash tugmalari va xato xabarlari foydalanuvchiga nima boʻlayotganini tushuntirishi kerak.
''')
add('book-matplotlib','Grafik va diagrammalar','Matplotlib: Figure, Axes va chiziqli grafik','Roʻyxatlar, import; mahalliy matplotlib paketi.','Axatov–Nazarov 156–165.',r'''
Matplotlib sonli maʼlumotni tasvirlaydi. Figure umumiy rasm, Axes esa oʻqlar va grafik joylashadigan maydondir. `fig, ax = plt.subplots()` bilan ularni ochiq ajratish bir nechta grafikda chalkashlikni kamaytiradi.
```py norun
import matplotlib.pyplot as plt
x = [-2, -1, 0, 1, 2]
y = [n * n for n in x]
fig, ax = plt.subplots()
ax.plot(x, y, marker="o", color="purple", label="y = x²")
ax.set(title="Kvadrat funksiya", xlabel="x", ylabel="y")
ax.grid(alpha=0.25)
ax.legend()
fig.tight_layout()
fig.savefig("kvadrat.png", dpi=150)
plt.show()
```
## Nuqtalar va egri chiziq
plot berilgan nuqtalarni tartib bilan bogʻlaydi. Uzluksiz funksiya tasviri koʻproq namunaviy nuqtalar bilan silliqroq koʻrinadi; bu hisobning aniq matematik isboti emas. Oʻqlar faqat birinchi chorak bilan cheklanmaydi: manfiy qiymatlar ham koʻrsatiladi.
## Saqlash va muhit
`savefig` rasmni tanlangan nomga yozadi. `show` grafik oynasini ochadi. Mahalliy muhitda paket `python -m pip install matplotlib` orqali oʻrnatiladi. Ushbu ilova oddiy kod natijasini matn sifatida koʻrsatadi; grafik oynasi uchun namuna tashqi Python’da bajariladi.
''')
add('book-charts','Grafik va diagrammalar','Ustun, histogramma va doiraviy diagramma','Matplotlib asoslari.','Axatov–Nazarov 166–168.',r'''
Diagramma turi maʼlumot savoliga mos tanlanadi. `bar()` kategoriyalarni taqqoslaydi. `hist()` sonli kuzatuvlarni intervallarga taqsimlab chastotani koʻrsatadi. `pie()` musbat jami ichidagi ulushlar uchun ishlatiladi. Histogramma ustunli koʻrinsa ham, tayyor kategoriyalar diagrammasi bilan bir xil emas.
```py norun
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
axes[0].bar(["Python", "Math", "English"], [18, 12, 20], color="mediumpurple")
axes[0].set(title="Guruhlar", ylabel="Oʻquvchilar soni")
axes[1].hist([10, 12, 12, 16, 18, 21, 24], bins=[10, 15, 20, 25], edgecolor="white")
axes[1].set(title="Mashgʻulot davomiyligi", xlabel="Daqiqa", ylabel="Chastota")
fig.tight_layout()
plt.show()
```
## Taqqoslashni adolatli qilish
Oʻq nomlari, birliklar va mazmunli sarlavhani yozing. Ustunli taqqoslashda nol boshlanishi koʻpincha muhim. Rangni yagona maʼno tashuvchisi qilmang. Doiraviy diagrammada kategoriyalar juda koʻp boʻlsa, ustunlar odatda aniqroq oʻqiladi.
!> `contour()` doiraviy ulush diagrammasi emas. U ikki koordinatali funksiyaning bir xil qiymat chiziqlarini koʻrsatadi. Kitobdagi atamalarni shu farq bilan oʻqing.
''')
add('book-3d','Grafik va diagrammalar','Kontur va 3D sirt','12.10 NumPy, Matplotlib.','Axatov–Nazarov 168–170.',r'''
Ikki oʻzgaruvchili z=f(x,y) funksiyada bitta sonlar roʻyxati yetmaydi. `meshgrid()` x va y qiymatlaridan koordinata toʻrini yaratadi. Z shu toʻrning har nuqtasida hisoblanadi. X, Y, Z shakllari bir-biriga mos boʻlishi kerak.
```py norun
import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(-2, 2, 35)
y = np.linspace(-2, 2, 35)
X, Y = np.meshgrid(x, y)
Z = X ** 2 + Y ** 2
fig = plt.figure(figsize=(9, 4))
flat = fig.add_subplot(121)
flat.contour(X, Y, Z, levels=8)
flat.set(title="Teng qiymat chiziqlari", xlabel="x", ylabel="y")
surface = fig.add_subplot(122, projection="3d")
surface.plot_surface(X, Y, Z, cmap="viridis")
surface.set(xlabel="x", ylabel="y", zlabel="z")
fig.tight_layout()
plt.show()
```
## Ikki koʻrinish bir maʼlumot haqida
Kontur balandlikning teng chiziqlarini tekislikda, 3D sirt esa balandlikni uchinchi oʻqda koʻrsatadi. Perspektiva ayrim farqlarni yashirishi mumkin; sonli taqqoslash uchun kontur yoki jadval foydaliroq boʻlishi mumkin. Toʻrni haddan tashqari zich qilish vaqt va xotira sarfini oshiradi.
''')
add('book-tk-files','Tkinter interfeysi','Fayl dialogi va menyu','Tkinter, fayllar va istisnolar.','Aripov–Otahanov 178–180.',r'''
Fayl dialogi foydalanuvchiga faylni tanlash imkonini beradi. `askopenfilename()` fayl mazmunini emas, yoʻlini qaytaradi. Tanlash bekor qilinsa boʻsh satr kelishi mumkin. Yoʻlni olgandan keyin fayl alohida ochiladi va xatoliklar boshqariladi.
```py norun
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
root = tk.Tk()
root.title("Mirae — matn oʻqish")
matn = ScrolledText(root, width=60, height=18)
matn.pack(fill="both", expand=True)
def ochish():
    yol = filedialog.askopenfilename(filetypes=[("Matn", "*.txt")])
    if not yol:
        return
    try:
        with open(yol, encoding="utf-8") as f:
            mazmun = f.read(200000)
    except (OSError, UnicodeError) as e:
        messagebox.showerror("Oʻqib boʻlmadi", str(e))
        return
    matn.delete("1.0", "end")
    matn.insert("1.0", mazmun)
menu = tk.Menu(root)
fayl = tk.Menu(menu, tearoff=False)
fayl.add_command(label="Ochish", command=ochish)
fayl.add_separator()
fayl.add_command(label="Chiqish", command=root.destroy)
menu.add_cascade(label="Fayl", menu=fayl)
root.config(menu=menu)
root.mainloop()
```
## Tanlash va oʻqish alohida amallar
Filetypes foydalanuvchiga filtrlashda yordam beradi, ammo faylning haqiqiy formatini isbotlamaydi. Bu namuna UTF-8 matn kutadi va oʻqishni 200000 belgigacha cheklaydi. Katta faylning hammasini darhol ochish interfeysni band qilishi mumkin.
## Menyuning vazifasi
Menyu koʻp ishlatiladigan amallarni guruhlaydi. `add_command` bitta amal, `add_cascade` esa ichki menyu qoʻshadi. Chiqish kabi buyruqda ham funksiya nomi uzatiladi. Foydalanuvchi oʻzgartirgan matnni saqlaydigan muharrir yaratilsa, chiqishdan oldin saqlanmagan oʻzgarishlar alohida tekshirilishi kerak.
''')

assert not errors,errors
out=ROOT/'src/data/book-lessons.json';out.write_text(json.dumps(LESSONS,ensure_ascii=False,indent=2))
print(f'{len(LESSONS)} supplementary lessons; code syntax checked; GUI examples require local Python')
