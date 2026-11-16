from dsl import SECTION, TOPIC, P, Q, F, PR, L

# Section 14 — practical workshop built from the "Mustaqil ish uchun topshiriqlar" and worked
# examples of M. M. Aripov, N. A. Otahanov, "Python dasturlash tili" (oʻquv qoʻllanma).
# Workshop topics are code-heavy: 3 P + 1 Q + 14 code tasks + 2 online problems.

SECTION(14, "Amaliy mashgʻulotlar", "Kitob asosidagi masalalar: formulalardan maʼlumotlar bazasigacha", "🛠")

# ---------------------------------------------------------------- 14.1
TOPIC("am-formulalar", "Formulalar va hisob-kitob", "Matematik ifodalarni Python'da toʻgʻri yozish (kitob: 1–2-§)", 30, r'''
Bu boʻlim — **amaliyot ustaxonasi**. Har bir mavzuda qisqa eslatma, kitobdan yechilgan masala va 14 ta kod yozish topshirigʻi bor. Avval oʻzingiz yeching — qiynalsangiz, maslahat va yechimga qarang.

## Eslatma: ifodalarni yozish
| Matematikada | Python'da |
|---|---|
| a·b | `a * b` |
| a/b (kasr) | `a / b` |
| aⁿ | `a ** n` |
| √x | `math.sqrt(x)` yoki `x ** 0.5` |
| \|x\| | `abs(x)` |
| sin²x | `math.sin(x) ** 2` |
| π, e | `math.pi`, `math.e` |

!> Eng koʻp uchraydigan xato — **qavslar**. `a / b + c` va `a / (b + c)` — butunlay boshqa ifodalar. Kasrning surati yoki maxraji bir nechta haddan iborat boʻlsa, uni doim qavsga oling.

## Yechilgan masala: kub (kitob, 1-§, 3-topshiriq)
Kubning qirrasi `a` maʼlum. Yon sirti `S = 4a²`, hajmi `V = a³`.

```py input=3
a = float(input("Qirra: "))
yon_sirt = 4 * a ** 2
hajm = a ** 3
print("Yon sirt:", yon_sirt)
print("Hajm:", hajm)
```

## Murakkab formulani boʻlaklab yozing
Ifoda uzun boʻlsa, uni oraliq oʻzgaruvchilarga boʻling — xato topish oson boʻladi:

```py
import math

x, y = 2.0, 0.5
surat = x + y
maxraj = x - y
t = surat / maxraj + math.sin(x) ** 2
print(round(t, 4))
```

## Haqiqiy sonlarni taqqoslash (kitob, 2.2-boʻlim)
```py
import math

a = 0.1 + 0.2
print(a == 0.3, math.isclose(a, 0.3))
print(round(a, 10) == 0.3)
```

## math modulining eng kerakli funksiyalari
```py
import math

print(math.sqrt(16), math.hypot(3, 4), math.dist((0, 0), (6, 8)))
print(math.floor(-2.5), math.ceil(-2.5), math.trunc(-2.5))
print(round(math.degrees(math.pi), 2), round(math.radians(180), 5))
print(math.factorial(5), math.gcd(12, 18), math.lcm(4, 6))
```

> Natijani chiqarishda `round(x, 2)` yoki `f"{x:.2f}"` ishlating — `0.30000000000000004` kabi "dum"lar yoʻqoladi.
''', [
    P('print(-2 ** 2, (-2) ** 2)', "4 4", "-4 -4", "4 -4",
      why="`**` unar minusdan kuchliroq: `-2 ** 2` = `-(2 ** 2)` = `-4`."),
    P('a, b, c = 6, 2, 1\nprint(a / b + c, a / (b + c))', "4.0 4.0", "3.0 2.0", "4 2"),
    P('import math\nprint(math.floor(-3.7), int(-3.7))', "-3 -3", "-4 -4", "-3 -4"),
    Q("`x/(2y)` ni Python'da qanday yozish kerak?", "`x / (2 * y)`", "`x / 2y`", "`x / 2 * y`", "`x : 2 * y`"),
    PR("Yigʻindi, ayirma, koʻpaytma", "Kirishda ikki haqiqiy son `a b`. Ularning yigʻindisi, ayirmasi va koʻpaytmasini alohida qatorlarda, `round(..., 2)` bilan chiqaring (kitob, 1-§, 2-topshiriq).",
      "a, b = map(float, input().split())\nprint(round(a + b, 2))\nprint(round(a - b, 2))\nprint(round(a * b, 2))", "2.5 1.5", "0.1 0.2", "-3 4", lv=1),
    PR("Kub", "Kirishda kub qirrasi `a` (butun son). Birinchi qatorda yon sirti (`4a²`), ikkinchisida hajmi (`a³`) chiqsin (kitob, 1-§, 3-topshiriq).",
      "a = int(input())\nprint(4 * a ** 2)\nprint(a ** 3)", "3", "10", "1", lv=1),
    F("Kasrli ifoda", "`ifoda(a, b, c)` — `ab/c + c/(a + b)` qiymati, 4 xona aniqlikda. `c = 0` yoki `a + b = 0` boʻlsa Python oʻzi `ZeroDivisionError` beradi.",
      "def ifoda(a, b, c):\n    return round(a * b / c + c / (a + b), 4)",
      "ifoda(2, 3, 4)", "ifoda(1, 1, 1)", "ifoda(5, -5, 2)", "ifoda(1.5, 2, 0.5)", lv=1),
    F("Trigonometrik ifoda", "`t(x, y)` — `(x + y)/(x − y) + sin²x` qiymati (`x` radianda), 4 xona aniqlikda.",
      "import math\n\n\ndef t(x, y):\n    return round((x + y) / (x - y) + math.sin(x) ** 2, 4)",
      "t(2, 0.5)", "t(0, 1)", "t(math.pi / 2, 0)", lv=2),
    F("Ikki nuqta orasidagi masofa", "`masofa(x1, y1, x2, y2)` — tekislikdagi ikki nuqta orasidagi masofa, 3 xona.",
      "import math\n\n\ndef masofa(x1, y1, x2, y2):\n    return round(math.hypot(x2 - x1, y2 - y1), 3)",
      "masofa(0, 0, 3, 4)", "masofa(1, 1, 1, 1)", "masofa(-2, 3, 4, -5)", "masofa(0.5, 0, 0, 0.5)", lv=1),
    F("Geron formulasi", "`geron(a, b, c)` — tomonlari boʻyicha uchburchak yuzi (2 xona): `p = (a+b+c)/2`, `S = √(p(p−a)(p−b)(p−c))`. Bunday uchburchak mavjud boʻlmasa `ValueError`.",
      "import math\n\n\ndef geron(a, b, c):\n    if a + b <= c or a + c <= b or b + c <= a:\n        raise ValueError('uchburchak mavjud emas')\n    p = (a + b + c) / 2\n    return round(math.sqrt(p * (p - a) * (p - b) * (p - c)), 2)",
      "geron(3, 4, 5)", "geron(5, 5, 5)", "geron(1, 2, 3)", "geron(7, 8, 9)", lv=2),
    F("Doira", "`doira(r)` — `(aylana uzunligi, yuzi)` kortejini 2 xona aniqlikda qaytarsin.",
      "import math\n\n\ndef doira(r):\n    return round(2 * math.pi * r, 2), round(math.pi * r ** 2, 2)",
      "doira(1)", "doira(10)", "doira(0.5)", lv=1),
    F("Gradusda trigonometriya", "`trig(gradus)` — burchak **gradusda** berilgan. `(sin, cos)` qiymatlarini 4 xona aniqlikda qaytarsin.",
      "import math\n\n\ndef trig(gradus):\n    r = math.radians(gradus)\n    return round(math.sin(r), 4), round(math.cos(r), 4)",
      "trig(30)", "trig(90)", "trig(180)", "trig(45)", lv=1),
    F("Murakkab foiz", "`omonat(summa, foiz, yil)` — yillik `foiz` % bilan har yili qoʻshilib boradigan omonat `yil` yildan keyin necha boʻladi (2 xona): `summa·(1 + foiz/100)^yil`.",
      "def omonat(summa, foiz, yil):\n    return round(summa * (1 + foiz / 100) ** yil, 2)",
      "omonat(1000000, 20, 3)", "omonat(500, 10, 0)", "omonat(100, 7.5, 10)", lv=1),
    F("Taqqoslash", "`teng(a, b)` — ikki haqiqiy son \"amalda\" tengmi? (`math.isclose` bilan, `abs_tol=1e-9`)",
      "import math\n\n\ndef teng(a, b):\n    return math.isclose(a, b, abs_tol=1e-9)",
      "teng(0.1 + 0.2, 0.3)", "teng(1.0, 1.1)", "teng(0.0, 1e-12)", "teng(1e10, 1e10 + 1e-5)", lv=1),
    F("Raqamlar", "`raqamlar(n)` — uch xonali `n` ning raqamlarini `//` va `%` bilan ajratib, `(yuzlar, oʻnlar, birlar, yigʻindi)` qaytarsin.",
      "def raqamlar(n):\n    y, o, b = n // 100, n // 10 % 10, n % 10\n    return y, o, b, y + o + b",
      "raqamlar(472)", "raqamlar(100)", "raqamlar(999)", lv=1),
    F("Soniyalar", "`soat(s)` — soniyalarni `(soat, daqiqa, soniya)` ga aylantirsin (`divmod` bilan).",
      "def soat(s):\n    h, q = divmod(s, 3600)\n    m, sec = divmod(q, 60)\n    return h, m, sec",
      "soat(3725)", "soat(59)", "soat(86399)", lv=1),
    F("Tana massasi indeksi", "`bmi(vazn, boy_sm)` — `vazn / boy²` (boʻy metrda), 1 xona aniqlikda.",
      "def bmi(vazn, boy_sm):\n    return round(vazn / (boy_sm / 100) ** 2, 1)",
      "bmi(70, 175)", "bmi(50, 160)", "bmi(95, 182)", lv=1),
    PR("Harorat", "Kirishda Selsiy boʻyicha harorat (haqiqiy son). Farengeytga (`F = C·9/5 + 32`) va Kelvinga (`K = C + 273.15`) aylantirib, `F=... K=...` koʻrinishida 1 xona aniqlikda chiqaring.",
      "c = float(input())\nprint(f'F={c * 9 / 5 + 32:.1f} K={c + 273.15:.1f}')", "36.6", "-40", "100", lv=1),
    L("acmp", 59),
    L("acmp", 8),
])

# ---------------------------------------------------------------- 14.2
TOPIC("am-tarmoqlanish", "Tarmoqlanish masalalari", "if/elif/else bilan qaror qabul qilish (kitob: 3-§)", 30, r'''
## Eslatma
- Shart **mantiqiy ifoda**: `x > 0`, `a % 2 == 0`, `0 < x < 10`, `a > 0 and b > 0`.
- `elif` zanjirida birinchi rost shart bajariladi — **tartib muhim**.
- Masalaning **barcha holatlarini** sanab chiqing: musbat, manfiy, nol, teng qiymatlar…

## Yechilgan masala: Ax³ + Bx = 0 (kitob, 3-§, 5-topshiriq)
Tenglamani koʻpaytuvchilarga ajratamiz: `x(Ax² + B) = 0`. Demak `x = 0` doim ildiz, qolgani `x² = −B/A` ga bogʻliq:

| Holat | Ildizlar soni |
|---|---|
| A = 0, B = 0 | cheksiz (har qanday x) |
| A = 0, B ≠ 0 | 1 (x = 0) |
| A ≠ 0, −B/A > 0 | 3 (0 va ±√(−B/A)) |
| A ≠ 0, −B/A ≤ 0 | 1 |

```py
def ildizlar_soni(a, b):
    if a == 0:
        return "cheksiz" if b == 0 else 1
    return 3 if -b / a > 0 else 1


for a, b in [(0, 0), (0, 5), (1, -4), (2, 3)]:
    print(f"A={a}, B={b}:", ildizlar_soni(a, b))
```

## Yechilgan masala: ot yurishi (kitob, 4-§, 6-topshiriq)
Ot `(a, b)` katakdan bir yurishda `(c, d)` ga oʻta oladimi? Ot "Г" harfi shaklida yuradi: bir yoʻnalishda 1, ikkinchisida 2 katak.

```py
def ot(a, b, c, d):
    dx, dy = abs(a - c), abs(b - d)
    return {dx, dy} == {1, 2}


print(ot(1, 1, 2, 3), ot(4, 4, 6, 5), ot(1, 1, 3, 3))
```

> `{dx, dy} == {1, 2}` — ikkala variantni (1 va 2, yoki 2 va 1) bitta shartda tekshiradi. Toʻplamlar bilan chiroyli hiyla!

!> Shartlarni tekshirishda **chegaraviy qiymatlarni** unutmang: `>=` yoki `>`? Masalan, ball aynan 86 boʻlsa nima boʻladi?
''', [
    P('x = 0\nif x > 0:\n    print("musbat")\nelif x < 0:\n    print("manfiy")\nelse:\n    print("nol")', "musbat", "manfiy", "None"),
    P('a = 15\nif a % 3 == 0:\n    print("3")\nelif a % 5 == 0:\n    print("5")\nelse:\n    print("yoʻq")', "5", "3\n5", "yoʻq"),
    P('print({abs(2 - 4), abs(5 - 4)} == {1, 2})', "False", "{1, 2}", "Xato"),
    Q("`if a > b: ... elif a > c: ...` zanjirida ikkala shart ham rost boʻlsa nima boʻladi?", "Faqat birinchi rost shartning bloki bajariladi", "Ikkala blok ham bajariladi", "Xato chiqadi", "Oxirgi rost shart bajariladi"),
    PR("Kattasi", "Kirishda ikki haqiqiy son `x y`. Ulardan kattasini chiqaring (`max` ishlatmasdan). Teng boʻlsa — istalgani (kitob, 3-§, 1-topshiriq).",
      "x, y = map(float, input().split())\nif x > y:\n    print(x)\nelse:\n    print(y)", "3 7.5", "-1 -4", "2 2", lv=1),
    PR("Eng kichigi", "Kirishda uchta haqiqiy son. Eng kichigini `min` ishlatmasdan chiqaring (3-§, 2-topshiriq).",
      "x, y, z = map(float, input().split())\nm = x\nif y < m:\n    m = y\nif z < m:\n    m = z\nprint(m)", "3 1 2", "5 5 -1", "0.5 0.25 9", lv=1),
    PR("Juft yoki toq", "Kirishda natural `N`. `juft` yoki `toq` deb chiqaring (3-§, 3-topshiriq).",
      "n = int(input())\nprint('juft' if n % 2 == 0 else 'toq')", "10", "7", "1", lv=1),
    F("Boʻluvchimi?", "`boluvchimi(a, b)` — `a` soni `b` ning boʻluvchisi boʻla oladimi? `a = 0` boʻlsa `False` (3-§, 4-topshiriq).",
      "def boluvchimi(a, b):\n    return a != 0 and b % a == 0",
      "boluvchimi(3, 12)", "boluvchimi(5, 12)", "boluvchimi(0, 5)", "boluvchimi(7, 0)", lv=1),
    F("Ax³ + Bx = 0", "`ildizlar_soni(a, b)` — tenglama ildizlari soni: `3`, `1` yoki `\"cheksiz\"` (3-§, 5-topshiriq; darsdagi jadval).",
      "def ildizlar_soni(a, b):\n    if a == 0:\n        return 'cheksiz' if b == 0 else 1\n    return 3 if -b / a > 0 else 1",
      "ildizlar_soni(0, 0)", "ildizlar_soni(0, 5)", "ildizlar_soni(1, -4)", "ildizlar_soni(2, 3)", "ildizlar_soni(-1, 0)", lv=2),
    F("Ot yurishi", "`ot(a, b, c, d)` — shaxmat oti `(a, b)` katakdan bir yurishda `(c, d)` ga oʻta oladimi? Koordinatalar 1..8; taxtadan tashqaridagi katak berilsa `False` (4-§, 6-topshiriq).",
      "def ot(a, b, c, d):\n    if not all(1 <= v <= 8 for v in (a, b, c, d)):\n        return False\n    return {abs(a - c), abs(b - d)} == {1, 2}",
      "ot(1, 1, 2, 3)", "ot(4, 4, 6, 5)", "ot(1, 1, 3, 3)", "ot(8, 8, 9, 10)", "ot(5, 5, 5, 5)", lv=2),
    F("Farzin urishi", "`farzin(x1, y1, x2, y2)` — `(x1, y1)` dagi farzin `(x2, y2)` katakni ura oladimi (bitta qator, ustun yoki diagonalda; katak oʻzi emas)?",
      "def farzin(x1, y1, x2, y2):\n    if (x1, y1) == (x2, y2):\n        return False\n    return x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2)",
      "farzin(4, 4, 4, 8)", "farzin(1, 1, 8, 8)", "farzin(2, 3, 4, 4)", "farzin(3, 3, 3, 3)", lv=1),
    F("Katak rangi", "`rang(x, y)` — shaxmat taxtasidagi `(x, y)` katak rangi: `a1` (`1, 1`) — `\"qora\"`, qoʻshnisi — `\"oq\"`.",
      "def rang(x, y):\n    return 'qora' if (x + y) % 2 == 0 else 'oq'",
      "rang(1, 1)", "rang(1, 2)", "rang(8, 8)", "rang(5, 2)", lv=1),
    F("Kvadrat tenglama", "`yech(a, b, c)` — `ax² + bx + c = 0` ning haqiqiy ildizlari kortejini (oʻsish tartibida, 2 xona) qaytarsin: 2 ta, 1 ta yoki `()`. `a = 0` boʻlsa `ValueError`.",
      "import math\n\n\ndef yech(a, b, c):\n    if a == 0:\n        raise ValueError('a nolga teng')\n    d = b * b - 4 * a * c\n    if d < 0:\n        return ()\n    if d == 0:\n        return (round(-b / (2 * a), 2),)\n    r = sorted([(-b - math.sqrt(d)) / (2 * a), (-b + math.sqrt(d)) / (2 * a)])\n    return tuple(round(x, 2) for x in r)",
      "yech(1, -3, 2)", "yech(1, 2, 1)", "yech(1, 0, 1)", "yech(-2, 4, 6)", "yech(0, 1, 1)", lv=2),
    F("Uchburchak turi", "`tur(a, b, c)` — `\"teng tomonli\"`, `\"teng yonli\"`, `\"turli tomonli\"` yoki (uchburchak tengsizligi bajarilmasa) `\"mavjud emas\"`.",
      "def tur(a, b, c):\n    if a + b <= c or a + c <= b or b + c <= a:\n        return 'mavjud emas'\n    if a == b == c:\n        return 'teng tomonli'\n    if a == b or b == c or a == c:\n        return 'teng yonli'\n    return 'turli tomonli'",
      "tur(3, 3, 3)", "tur(3, 4, 4)", "tur(3, 4, 5)", "tur(1, 2, 3)", lv=1),
    F("Kabisa yil", "`kabisa(y)` — kabisa yilmi? (4 ga boʻlinadi va 100 ga boʻlinmaydi, yoki 400 ga boʻlinadi). `calendar` ishlatmang.",
      "def kabisa(y):\n    return y % 4 == 0 and y % 100 != 0 or y % 400 == 0",
      "kabisa(2024)", "kabisa(1900)", "kabisa(2000)", "kabisa(2026)", lv=1),
    F("Choraklar", "`chorak(x, y)` — nuqta qaysi chorakda: `1`–`4`; oʻqlardan birida yotsa `\"oʻqda\"`.",
      "def chorak(x, y):\n    if x == 0 or y == 0:\n        return 'oʻqda'\n    if x > 0:\n        return 1 if y > 0 else 4\n    return 2 if y > 0 else 3",
      "chorak(2, 3)", "chorak(-1, 5)", "chorak(-2, -2)", "chorak(4, -1)", "chorak(0, 7)", lv=1),
    F("Nuqta va doira", "`joy(x, y, r)` — markazi koordinata boshida, radiusi `r` boʻlgan doiraga nisbatan nuqta: `\"ichida\"`, `\"chegarada\"` yoki `\"tashqarida\"` (butun sonlar bilan, ildizsiz).",
      "def joy(x, y, r):\n    d = x * x + y * y\n    if d < r * r:\n        return 'ichida'\n    return 'chegarada' if d == r * r else 'tashqarida'",
      "joy(1, 1, 2)", "joy(3, 4, 5)", "joy(4, 4, 5)", "joy(0, 0, 1)", lv=1),
    F("Progressiv soliq", "`soliq(daromad)` — 1 000 000 gacha 0%, 1 000 000 dan 5 000 000 gacha boʻlgan qismiga 10%, 5 000 000 dan yuqori qismiga 20%. Jami soliqni butun son qilib qaytaring.",
      "def soliq(daromad):\n    s = 0\n    if daromad > 5_000_000:\n        s += (daromad - 5_000_000) * 20 // 100\n        daromad = 5_000_000\n    if daromad > 1_000_000:\n        s += (daromad - 1_000_000) * 10 // 100\n    return s",
      "soliq(800_000)", "soliq(3_000_000)", "soliq(5_000_000)", "soliq(10_000_000)", lv=2),
    L("acmp", 6),
    L("acmp", 10),
])

# ---------------------------------------------------------------- 14.3
TOPIC("am-sikllar", "Sikllar va qatorlar", "for/while bilan yigʻindilar, ketma-ketliklar va sonlar nazariyasi (kitob: 4-§)", 35, r'''
## Eslatma
- Takrorlanishlar soni **maʼlum** boʻlsa — `for`, shartga bogʻliq boʻlsa — `while`.
- Yigʻindi uchun `s = 0`, koʻpaytma uchun `p = 1` dan boshlang.
- `while` da shart oʻzgaruvchisi sikl ichida **oʻzgarishi** shart, aks holda sikl cheksiz boʻladi.

## Yechilgan masala: Evklid algoritmi (kitob, 4.3)
EKUB: toki `a ≠ b`, kattasidan kichigini ayiramiz.

```py input=48 18
a, b = map(int, input().split())
while a != b:
    if a > b:
        a = a - b
    else:
        b = b - a
print("EKUB =", a)
```

> Tezroq usul — qoldiq bilan: `while b: a, b = b, a % b`. Python'da tayyori ham bor: `math.gcd(a, b)`. EKUK esa `a * b // ekub(a, b)`.

## Yechilgan masala: qator yigʻindisi
`S = Σ (−1)ᵏ / (2k + 1)`, `k = 0..n` — bu qator `π/4` ga yaqinlashadi:

```py
import math

n = 100000
s = 0
for k in range(n + 1):
    s += (-1) ** k / (2 * k + 1)
print(round(4 * s, 4), round(math.pi, 4))
```

Faktorialli qatorlarda har qadamda `math.factorial` ni qayta hisoblash oʻrniga **oldingi hadni yangilang**:

```py
x, n = 1.0, 15
had, s = 1.0, 1.0               # e^x = 1 + x + x²/2! + ...
for k in range(1, n + 1):
    had *= x / k                 # oldingi haddan keyingisi
    s += had
print(round(s, 6))
```

## while + break: 0 kiritilguncha (kitob, 4.3)
```py input=5|7|-2|0
jami = 0
while True:
    a = int(input())
    if a == 0:
        break
    jami += a
print("Yigʻindi:", jami)
```
''', [
    P('s = 0\nfor k in range(1, 5):\n    s += k * k\nprint(s)', "16", "10", "25"),
    P('n, c = 100, 0\nwhile n > 1:\n    n //= 2\n    c += 1\nprint(c)', "7", "50", "5"),
    P('a, b = 0, 1\nfor _ in range(6):\n    a, b = b, a + b\nprint(a)', "5", "13", "6"),
    Q("`while` sikli qachon bir marta ham bajarilmaydi?", "Shart birinchi tekshiruvdayoq `False` boʻlsa", "Hech qachon — kamida bir marta bajariladi", "Faqat `break` boʻlsa", "Sikl ichida `print` boʻlmasa"),
    PR("EKUB", "Kirishda ikki natural son `a b`. Evklid algoritmi (ayirish yoki qoldiq) bilan EKUB ni chiqaring.",
      "a, b = map(int, input().split())\nwhile b:\n    a, b = b, a % b\nprint(a)", "48 18", "17 5", "100 100", lv=1),
    F("EKUK", "`ekuk(a, b)` — eng kichik umumiy karrali (`math` ishlatmasdan, oʻzingizning EKUB funksiyangiz bilan) (4-§, 2-topshiriq).",
      "def ekub(a, b):\n    while b:\n        a, b = b, a % b\n    return a\n\n\ndef ekuk(a, b):\n    return a * b // ekub(a, b)",
      "ekuk(4, 6)", "ekuk(7, 5)", "ekuk(12, 12)", "ekuk(1, 99)", lv=1),
    F("Fibonachchi", "`fib_katta(k)` — Fibonachchi ketma-ketligining (`0, 1, 1, 2, 3, 5, ...`) `k` dan katta boʻlgan birinchi hadi (4-§, 3-topshiriq).",
      "def fib_katta(k):\n    a, b = 0, 1\n    while a <= k:\n        a, b = b, a + b\n    return a",
      "fib_katta(10)", "fib_katta(1)", "fib_katta(0)", "fib_katta(1000)", lv=1),
    F("Ikkilangan faktorial", "`ikki_fakt(n)` — `n!!` = `n·(n−2)·(n−4)·...` (oxirgi ko‘paytuvchi 1 yoki 2); `0!! = 1` (4-§, 4-topshiriq).",
      "def ikki_fakt(n):\n    p = 1\n    while n > 1:\n        p *= n\n        n -= 2\n    return p",
      "ikki_fakt(7)", "ikki_fakt(8)", "ikki_fakt(0)", "ikki_fakt(1)", lv=1),
    F("Kvadratlar yigʻindisi", "`ikki_kvadrat(n)` — `a² + b² = n` shartini qanoatlantiruvchi barcha `(a, b)` juftlari (`0 ≤ a ≤ b`), `a` boʻyicha oʻsish tartibida (4-§, 5-topshiriq).",
      "def ikki_kvadrat(n):\n    r = []\n    a = 0\n    while 2 * a * a <= n:\n        b = round((n - a * a) ** 0.5)\n        if b * b == n - a * a:\n            r.append((a, b))\n        a += 1\n    return r",
      "ikki_kvadrat(25)", "ikki_kvadrat(50)", "ikki_kvadrat(3)", "ikki_kvadrat(0)", lv=2),
    F("Qator 1", "`qator1(n)` — `S = Σ_{k=1..n} ((1 − k)² + 1) / ((k − 1)! + 1)²` qiymati, 6 xona aniqlikda (4-§, 1a-topshiriq).",
      "import math\n\n\ndef qator1(n):\n    return round(sum(((1 - k) ** 2 + 1) / (math.factorial(k - 1) + 1) ** 2 for k in range(1, n + 1)), 6)",
      "qator1(1)", "qator1(5)", "qator1(20)", lv=2),
    F("Qator 2", "`qator2(n)` — `S = Σ_{k=0..n} (−1)ᵏ (k + 1) / (2k)!` qiymati, 6 xona (faktorialni har safar qayta hisoblamang, oldingi haddan foydalaning) (4-§, 1b-topshiriq).",
      "def qator2(n):\n    s, f = 0.0, 1\n    for k in range(n + 1):\n        if k > 0:\n            f *= (2 * k - 1) * (2 * k)\n        s += (-1) ** k * (k + 1) / f\n    return round(s, 6)",
      "qator2(0)", "qator2(3)", "qator2(15)", lv=2),
    F("π ni hisoblash", "`pi_taxmin(n)` — Leybnits qatori `4·Σ_{k=0..n} (−1)ᵏ/(2k+1)` bilan π ning taxminiy qiymati, 4 xona.",
      "def pi_taxmin(n):\n    return round(4 * sum((-1) ** k / (2 * k + 1) for k in range(n + 1)), 4)",
      "pi_taxmin(0)", "pi_taxmin(10)", "pi_taxmin(10000)", lv=1),
    F("Raqamlar yigʻindisi", "`raqam_yig(n)` — natural son raqamlari yigʻindisi (`while`, `%` va `//` bilan, `str` ishlatmasdan).",
      "def raqam_yig(n):\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    return s",
      "raqam_yig(472)", "raqam_yig(0)", "raqam_yig(99999)", "raqam_yig(1000001)", lv=1),
    F("Tub sonlar", "`tublar(n)` — `n` gacha (shu jumladan) barcha tub sonlar roʻyxati (har bir sonni `√x` gacha tekshiring).",
      "def tublar(n):\n    r = []\n    for x in range(2, n + 1):\n        d = 2\n        while d * d <= x and x % d:\n            d += 1\n        if d * d > x:\n            r.append(x)\n    return r",
      "tublar(30)", "tublar(2)", "tublar(1)", "len(tublar(1000))", lv=2),
    F("Mukammal sonlar", "`mukammal(n)` — `n` gacha mukammal sonlar (oʻzidan boshqa boʻluvchilari yigʻindisi oʻziga teng: 6 = 1+2+3).",
      "def mukammal(n):\n    return [x for x in range(2, n + 1) if sum(d for d in range(1, x // 2 + 1) if x % d == 0) == x]",
      "mukammal(30)", "mukammal(500)", "mukammal(5)", lv=2),
    F("Sonni teskari", "`teskari(n)` — natural son raqamlarini teskari tartibda yozilgan son (`while` bilan): `1230` → `321`.",
      "def teskari(n):\n    r = 0\n    while n:\n        r = r * 10 + n % 10\n        n //= 10\n    return r",
      "teskari(1230)", "teskari(7)", "teskari(12321)", lv=1),
    F("Kollats", "`kollats(n)` — `n` juft boʻlsa `n/2`, toq boʻlsa `3n+1` qoidasi bilan 1 ga yetguncha nechta qadam kerak.",
      "def kollats(n):\n    q = 0\n    while n != 1:\n        n = n // 2 if n % 2 == 0 else 3 * n + 1\n        q += 1\n    return q",
      "kollats(1)", "kollats(6)", "kollats(27)", lv=1),
    PR("Nolgacha yigʻindi", "Kirishda har qatorda bitta butun son, oxirgisi `0`. `0` gacha boʻlgan sonlar yigʻindisi va sonini `yigʻindi soni` koʻrinishida chiqaring (kitob, 4.3).",
      "s = c = 0\nwhile True:\n    a = int(input())\n    if a == 0:\n        break\n    s += a\n    c += 1\nprint(s, c)", "5\n7\n-2\n0", "0", "10\n10\n10\n0", lv=1),
    L("acmp", 147),
    L("acmp", 14),
])

# ---------------------------------------------------------------- 14.4
TOPIC("am-royxatlar", "Roʻyxat va matritsa masalalari", "Bir va ikki oʻlchovli roʻyxatlar bilan amaliy masalalar (kitob: 5-§)", 35, r'''
## Eslatma
- Masalada "nomeri", "oʻrni" deyilsa — odatda **1 dan** sanaladi; Python indekslari esa **0 dan**. `enumerate(a, 1)` buni hal qiladi.
- Matritsa — roʻyxatlar roʻyxati: `m[i][j]` — `i`-qator, `j`-ustun.
- `n` qator `m` ustunli matritsani `[[0] * m for _ in range(n)]` bilan yarating.

!> `[[0] * m] * n` — **xato!** Bu bitta qatorni `n` marta takrorlaydi (taxallus): bitta katakni oʻzgartirsangiz, butun ustun oʻzgaradi (kitob, 5.2-boʻlim).

```py
yomon = [[0] * 3] * 2
yaxshi = [[0] * 3 for _ in range(2)]
yomon[0][0] = 9
yaxshi[0][0] = 9
print(yomon)
print(yaxshi)
```

## Yechilgan masala: nomeri toq, oʻzi juft (kitob, 5-§, 1-topshiriq)
```py
a = [4, 7, 6, 2, 8, 3, 10]
s = 0
for nomer, x in enumerate(a, 1):
    if nomer % 2 == 1 and x % 2 == 0:
        s += x
print(s)                                   # 4 + 6 + 8 + 10
print(sum(x for i, x in enumerate(a, 1) if i % 2 and x % 2 == 0))
```

## Yechilgan masala: satrlardagi minimumlarning maksimumi (5-§, 5-topshiriq)
```py
m = [
    [3, 8, 1],
    [7, 5, 6],
    [2, 9, 4],
]
minimumlar = [min(qator) for qator in m]
print(minimumlar, "→", max(minimumlar))
```

## Matritsa bilan asosiy usullar
```py
m = [[1, 2, 3], [4, 5, 6]]
print([list(u) for u in zip(*m)])          # transponirlash
print([sum(q) for q in m])                 # qator yigʻindilari
print([sum(u) for u in zip(*m)])           # ustun yigʻindilari
print(max(max(q) for q in m))              # eng katta element
```

## Matritsani kiritish (kitob, 5.5)
```py input=2 3|1 2 3|4 5 6
n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
for qator in a:
    print(*qator)
```
''', [
    P('a = [5, 8, 1, 9]\nprint(sum(x for i, x in enumerate(a, 1) if i % 2 == 0))', "6", "14", "23"),
    P('m = [[0] * 2] * 2\nm[0][0] = 1\nprint(m)', "[[1, 0], [0, 0]]", "[[1, 1], [0, 0]]", "Xato"),
    P('m = [[1, 2], [3, 4], [5, 6]]\nprint(len(m), len(m[0]), m[2][1])', "2 3 5", "3 2 5", "3 2 4"),
    Q("`a = b` yozilgandan keyin `b.append(1)` qilinsa, `a` ga nima boʻladi (`b` — roʻyxat)?", "`a` ham oʻzgaradi — ikkalasi bitta roʻyxatga ishora qiladi", "`a` oʻzgarmaydi", "Xato chiqadi", "`a` boʻshab qoladi"),
    F("Toq oʻrindagi juftlar", "`toq_orin_juft(a)` — nomeri (1 dan) toq, oʻzi juft boʻlgan elementlar yigʻindisi (5-§, 1-topshiriq).",
      "def toq_orin_juft(a):\n    return sum(x for i, x in enumerate(a, 1) if i % 2 == 1 and x % 2 == 0)",
      "toq_orin_juft([4, 7, 6, 2, 8, 3, 10])", "toq_orin_juft([1, 2, 3])", "toq_orin_juft([])", lv=1),
    F("Juftlik yigʻindilari", "`chet_max(a)` — `max(a₁+aₙ, a₂+aₙ₋₁, ...)` — boshidan va oxiridan juftlab olingan elementlar yigʻindilarining eng kattasi (juft uzunlik; kitobda n = 30) (5-§, 2-topshiriq).",
      "def chet_max(a):\n    n = len(a)\n    return max(a[i] + a[n - 1 - i] for i in range(n // 2))",
      "chet_max([1, 5, 2, 8])", "chet_max([3, 3])", "chet_max(list(range(30)))", "chet_max([-1, -9, 4, 0, 2, -3])", lv=1),
    F("Nechta xil", "`xil(a)` — roʻyxatda nechta har xil element bor (5-§, 3-topshiriq).",
      "def xil(a):\n    return len(set(a))",
      "xil([1, 2, 2, 3, 3, 3])", "xil([])", "xil([7] * 10)", lv=1),
    F("Qatorlar maksimumi", "`qator_max(m)` — matritsaning har bir qatoridagi eng katta element roʻyxati (5-§, 4-topshiriq).",
      "def qator_max(m):\n    return [max(q) for q in m]",
      "qator_max([[3, 8, 1], [7, 5, 6], [2, 9, 4]])", "qator_max([[5]])", "qator_max([[-1, -2], [0, -5]])", lv=1),
    F("Minimumlar maksimumi", "`maksmin(m)` — har bir qatordagi eng kichik elementlar orasidan eng kattasi (5-§, 5-topshiriq).",
      "def maksmin(m):\n    return max(min(q) for q in m)",
      "maksmin([[3, 8, 1], [7, 5, 6], [2, 9, 4]])", "maksmin([[1, 2], [3, 4]])", "maksmin([[-5, 10], [-1, -1]])", lv=1),
    F("Transponirlash", "`trans(m)` — matritsani transponirlang (qatorlar ustunga), natija roʻyxatlar roʻyxati.",
      "def trans(m):\n    return [list(u) for u in zip(*m)]",
      "trans([[1, 2, 3], [4, 5, 6]])", "trans([[1]])", "trans([[1, 2]])", lv=1),
    F("Diagonallar", "`diagonal(m)` — kvadrat matritsaning bosh va yordamchi diagonallari yigʻindisi; markaziy element (toq oʻlchamda) bir marta qoʻshilsin.",
      "def diagonal(m):\n    n = len(m)\n    s = sum(m[i][i] + m[i][n - 1 - i] for i in range(n))\n    return s - (m[n // 2][n // 2] if n % 2 else 0)",
      "diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]])", "diagonal([[1, 1], [1, 1]])", "diagonal([[5]])", lv=2),
    F("Matritsalarni koʻpaytirish", "`kopaytir(a, b)` — `a` (n×k) va `b` (k×m) matritsalar koʻpaytmasi. Oʻlchamlar mos kelmasa `ValueError`.",
      "def kopaytir(a, b):\n    if len(a[0]) != len(b):\n        raise ValueError('oʻlchamlar mos emas')\n    return [[sum(a[i][t] * b[t][j] for t in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]",
      "kopaytir([[1, 2], [3, 4]], [[5, 6], [7, 8]])", "kopaytir([[1, 2, 3]], [[1], [2], [3]])", "kopaytir([[1, 2]], [[1, 2]])", lv=2),
    F("90° burish", "`bur(m)` — matritsani soat strelkasi boʻyicha 90° burang.",
      "def bur(m):\n    return [list(q) for q in zip(*m[::-1])]",
      "bur([[1, 2], [3, 4]])", "bur([[1, 2, 3]])", "bur([[1, 2, 3], [4, 5, 6], [7, 8, 9]])", lv=2),
    F("Ikkinchi katta", "`ikkinchi(a)` — roʻyxatdagi **har xil** qiymatlar orasida ikkinchi eng kattasi; bunday qiymat boʻlmasa `None`.",
      "def ikkinchi(a):\n    s = sorted(set(a), reverse=True)\n    return s[1] if len(s) > 1 else None",
      "ikkinchi([5, 9, 9, 3])", "ikkinchi([4, 4])", "ikkinchi([1, 2])", "ikkinchi([])", lv=1),
    F("Siklik siljitish", "`siljit(a, k)` — roʻyxatni `k` qadam oʻngga siklik siljiting (`k` uzunlikdan katta yoki manfiy boʻlishi mumkin).",
      "def siljit(a, k):\n    if not a:\n        return []\n    k %= len(a)\n    return a[-k:] + a[:-k] if k else a[:]",
      "siljit([1, 2, 3, 4, 5], 2)", "siljit([1, 2, 3], 4)", "siljit([1, 2, 3], -1)", "siljit([], 3)", lv=2),
    F("Chuqur nusxa", "`nusxa(m)` — matritsaning **mustaqil** nusxasini qaytarsin (`copy` modulisiz): nusxani oʻzgartirish aslini buzmasin.",
      "def nusxa(m):\n    return [q[:] for q in m]",
      "(a := [[1, 2], [3, 4]], b := nusxa(a), b[0].append(9), a)[-1]", "nusxa([[5]])", "(a := [[1]], nusxa(a) is a, nusxa(a)[0] is a[0])[1:]", lv=2),
    F("Egar nuqtalar", "`egar(m)` — oʻz qatorida eng kichik, oʻz ustunida eng katta boʻlgan elementlarning `(qator, ustun)` indekslari (0 dan) roʻyxati.",
      "def egar(m):\n    return [(i, j) for i, q in enumerate(m) for j, x in enumerate(q) if x == min(q) and x == max(r[j] for r in m)]",
      "egar([[9, 8, 7], [5, 3, 2], [6, 6, 7]])", "egar([[1, 2], [3, 4]])", "egar([[1, 2], [2, 1]])", lv=3),
    PR("Qator yigʻindilari", "Kirishda birinchi qatorda `n m`, keyin `n` ta qatorda `m` tadan butun son. Har bir qator yigʻindisini bitta qatorda boʻsh joy bilan, ikkinchi qatorda esa butun matritsaning eng katta elementini chiqaring.",
      "n, m = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(n)]\nprint(*[sum(q) for q in a])\nprint(max(max(q) for q in a))", "2 3\n1 2 3\n4 5 6", "1 1\n-7", "3 2\n0 0\n5 -5\n2 9", lv=1),
    L("lc", "richest-customer-wealth"),
    L("lc", "matrix-diagonal-sum"),
])

# ---------------------------------------------------------------- 14.5
TOPIC("am-satrlar", "Satr masalalari", "Matnni tahlil qilish, almashtirish va hisoblash (kitob: 6-§)", 30, r'''
## Eslatma
| Vazifa | Usul |
|---|---|
| belgi necha marta | `s.count("b")` |
| almashtirish | `s.replace(".", "...")` |
| oxirgi uchrashuv oʻrni | `s.rfind(",")` (topilmasa `-1`) |
| har xil belgilar | `len(set(s))` |
| soʻzlarga ajratish | `s.split()` |
| raqammi / harfmi | `ch.isdigit()`, `ch.isalpha()` |
| teskari | `s[::-1]` |

> Satr **oʻzgarmas** (immutable): `s.replace(...)` yangi satr qaytaradi, `s` oʻzi oʻzgarmaydi. Natijani oʻzgaruvchiga saqlang.

## Yechilgan masala: matndagi eng katta son (kitob, 6-§, 5-topshiriq)
Matndan sonlarni ajratib olishning ikki usuli — qoʻlda va `re` bilan:

```py
import re

matn = "Sinfda 28 oʻquvchi, 3 ta ustoz va 145 ta kitob bor"

sonlar, joriy = [], ""
for ch in matn + " ":
    if ch.isdigit():
        joriy += ch
    elif joriy:
        sonlar.append(int(joriy))
        joriy = ""
print(sonlar, max(sonlar))

print(max(map(int, re.findall(r"\d+", matn))))
```

## Oʻzbek lotin alifbosidagi tuzoqlar
`oʻ`, `gʻ` harflaridagi `ʻ` belgisi alohida belgi. `title()` uni soʻz chegarasi deb hisoblaydi:

```py
print("oʻzbekiston".title())                     # OʻZbekiston — xato!
soz = "oʻzbekiston"
print(soz[0].upper() + soz[1:])                  # Oʻzbekiston — toʻgʻri
print(len("gʻoya"), list("gʻoya"))
```

## Palindrom tekshiruvi
```py
matn = "Ana, ona!"
toza = "".join(ch.lower() for ch in matn if ch.isalnum())
print(toza, toza == toza[::-1])
```
''', [
    P('s = "a,b,,c"\nprint(s.rfind(","), s.count(","))', "4 2", "5 3", "-1 3"),
    P('s = "salom"\ns.upper()\nprint(s)', "SALOM", "Salom", "None"),
    P('print("gʻoz".title())', "Gʻoz", "GʻOZ", "gʻoz"),
    Q("`s.find(x)` topa olmasa nima qaytaradi?", "`-1`", "`None`", "`0`", "`ValueError` chiqaradi"),
    F("b harfi", "`b_soni(s)` — matnda `b` harfi (katta-kichik farqsiz) necha marta uchraydi (6-§, 1-topshiriq).",
      "def b_soni(s):\n    return s.lower().count('b')",
      'b_soni("Bobur bog‘da baliq tutdi")', 'b_soni("")', 'b_soni("BBb")', lv=1),
    F("Uch nuqta", "`uch_nuqta(s)` — har bir `.` ni `...` bilan almashtiring (6-§, 2-topshiriq).",
      "def uch_nuqta(s):\n    return s.replace('.', '...')",
      'uch_nuqta("Salom. Qalaysan.")', 'uch_nuqta("nuqtasiz")', 'uch_nuqta("..")', lv=1),
    F("Oxirgi vergul", "`oxirgi_vergul(s)` — oxirgi vergul **nechanchi** oʻrinda (1 dan); vergul yoʻq boʻlsa `0` (6-§, 3-topshiriq).",
      "def oxirgi_vergul(s):\n    return s.rfind(',') + 1",
      'oxirgi_vergul("olma, nok, uzum")', 'oxirgi_vergul("vergulsiz")', 'oxirgi_vergul(",")', lv=1),
    F("Har xil belgilar", "`har_xil(s)` — matnda necha xil belgi qatnashgan (boʻsh joy ham belgi) (6-§, 4-topshiriq).",
      "def har_xil(s):\n    return len(set(s))",
      'har_xil("salom dunyo")', 'har_xil("")', 'har_xil("aaa")', lv=1),
    F("Eng katta son", "`eng_katta(s)` — matnda yozilgan (raqamlar ketma-ketligidan iborat) eng katta son; son yoʻq boʻlsa `None` (6-§, 5-topshiriq).",
      "def eng_katta(s):\n    sonlar, j = [], ''\n    for ch in s + ' ':\n        if ch.isdigit():\n            j += ch\n        elif j:\n            sonlar.append(int(j))\n            j = ''\n    return max(sonlar) if sonlar else None",
      'eng_katta("Sinfda 28 oʻquvchi, 3 ta ustoz va 145 ta kitob")', 'eng_katta("son yoʻq")', 'eng_katta("007 va 8")', 'eng_katta("12abc34")', lv=2),
    F("Palindrom", "`palindrommi(s)` — faqat harf va raqamlarni hisobga olib (katta-kichik farqsiz) matn palindrommi?",
      "def palindrommi(s):\n    t = ''.join(ch.lower() for ch in s if ch.isalnum())\n    return t == t[::-1]",
      'palindrommi("Ana, ona!")', 'palindrommi("Kiyik")', 'palindrommi("Python")', 'palindrommi("")', lv=1),
    F("Eng uzun soʻz", "`eng_uzun(s)` — eng uzun soʻz (soʻzlar boʻsh joy bilan ajratilgan, tinish belgilari `.,!?` olib tashlanadi); bir xil uzunlikda birinchisi. Boʻsh matnda `\"\"`.",
      "def eng_uzun(s):\n    sozlar = [w.strip('.,!?') for w in s.split()]\n    return max(sozlar, key=len) if sozlar else ''",
      'eng_uzun("Python juda sodda va qulay til!")', 'eng_uzun("")', 'eng_uzun("bir ikki uch")', lv=1),
    F("Bosh harflar", "`bosh_harf(s)` — har bir soʻzning faqat **birinchi** harfini kattalashtirsin, qolganini oʻzgartirmasin (`title()` `ʻ` dan keyin xato qiladi).",
      "def bosh_harf(s):\n    return ' '.join(w[0].upper() + w[1:] for w in s.split())",
      'bosh_harf("oʻzbekiston respublikasi")', 'bosh_harf("gʻafur gʻulom")', 'bosh_harf("")', 'bosh_harf("python 3.14")', lv=2),
    F("Sezar shifri", "`sezar(s, k)` — lotin harflarini alifboda `k` ta oldinga suring (katta-kichik saqlansin, `z` dan keyin `a`), boshqa belgilar oʻzgarmasin.",
      "def sezar(s, k):\n    r = ''\n    for ch in s:\n        if 'a' <= ch <= 'z':\n            r += chr((ord(ch) - 97 + k) % 26 + 97)\n        elif 'A' <= ch <= 'Z':\n            r += chr((ord(ch) - 65 + k) % 26 + 65)\n        else:\n            r += ch\n    return r",
      'sezar("Salom, Dunyo!", 3)', 'sezar("xyz", 3)', 'sezar(sezar("Python", 5), -5)', lv=2),
    F("Unlilar", "`unlilar(s)` — oʻzbek lotin alifbosidagi unlilar (`a e i o u oʻ`) soni, katta-kichik farqsiz. `oʻ` bitta unli sifatida sanalsin.",
      "def unlilar(s):\n    s = s.lower()\n    n = s.count('oʻ')\n    s = s.replace('oʻ', '')\n    return n + sum(s.count(v) for v in 'aeiou')",
      'unlilar("Oʻzbekiston")', 'unlilar("Toshkent")', 'unlilar("krb")', lv=2),
    F("Anagramma", "`anagrammi(a, b)` — ikki soʻz bir xil harflardan tuzilganmi (boʻsh joy va katta-kichik farqsiz)?",
      "def anagrammi(a, b):\n    t = lambda s: sorted(s.replace(' ', '').lower())\n    return t(a) == t(b)",
      'anagrammi("Ilon", "Loni")', 'anagrammi("kitob", "botik")', 'anagrammi("aa", "a")', lv=1),
    F("Qisqartma", "`qisqartma(s)` — soʻzlarning bosh harflaridan katta harflardagi qisqartma: `\"Toshkent davlat texnika universiteti\"` → `\"TDTU\"`.",
      "def qisqartma(s):\n    return ''.join(w[0].upper() for w in s.split())",
      'qisqartma("Toshkent davlat texnika universiteti")', 'qisqartma("")', 'qisqartma("Oliy Majlis")', lv=1),
    F("Soʻzlar chastotasi", "`chastota(s)` — har bir soʻz necha marta uchrashini lugʻat qilib qaytarsin (kichik harflarda, tinish belgilari `.,!?` olib tashlangan).",
      "def chastota(s):\n    d = {}\n    for w in s.lower().split():\n        w = w.strip('.,!?')\n        if w:\n            d[w] = d.get(w, 0) + 1\n    return d",
      'chastota("Bir, ikki. Bir uch bir!")', 'chastota("")', 'chastota("A a A")', lv=2),
    PR("Soʻzlarni teskari", "Kirishda bitta qator matn. Soʻzlar tartibini teskari qilib chiqaring (soʻzlar oʻzi oʻzgarmasin).",
      "print(' '.join(input().split()[::-1]))", "Men Python oʻrganyapman", "bir", "a b c d", lv=1),
    L("lc", "valid-palindrome"),
    L("exercism", "isogram"),
])

# ---------------------------------------------------------------- 14.6
TOPIC("am-funksiyalar", "Funksiyalar bilan masalalar", "Masalani kichik funksiyalarga boʻlib yechish (kitob: 7-§)", 35, r'''
## Eslatma
Kitobdagi asosiy gʻoya: agar bir hisob masalada **bir necha marta** kerak boʻlsa, uni funksiyaga chiqaring. Masala shunday qismlarga boʻlinadi:

- `kesma(x1, y1, x2, y2)` → kesma uzunligi;
- `yuza(...)` → uchburchak yuzi (kesma funksiyasidan 3 marta foydalanadi);
- `ichidami(...)` → nuqta uchburchakka tegishlimi (yuza funksiyasidan 4 marta).

## Yechilgan masala: toʻrt sonning eng kichigi (kitob, 7.2, 1-masala)
```py
def kichik(n, m):
    return n if n < m else m


a, b, c, d = 5.5, 2.25, 9.0, 3.75
print(kichik(kichik(a, b), kichik(c, d)))
```

!> Kitobdagi kodda sonlar `input()` bilan olinib, toʻgʻridan-toʻgʻri solishtiriladi. Lekin `input()` **satr** qaytaradi va satrlar alifbo boʻyicha taqqoslanadi: `"10" < "9"` — `True`! Sonni oʻqiganda doim `float(input())` yoki `int(input())` yozing.

```py
print("10" < "9", 10 < 9)
```

## Yechilgan masala: nuqta uchburchak ichidami? (kitob, 7.2, 2-masala)
Gʻoya: nuqtani uchlar bilan tutashtirsak, 3 ta kichik uchburchak hosil boʻladi. Nuqta ichida boʻlsa, ularning yuzlari yigʻindisi katta uchburchak yuziga teng.

```py
import math


def kesma(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)


def yuza(x1, y1, x2, y2, x3, y3):
    a, b, c = kesma(x1, y1, x2, y2), kesma(x2, y2, x3, y3), kesma(x1, y1, x3, y3)
    p = (a + b + c) / 2
    return math.sqrt(max(p * (p - a) * (p - b) * (p - c), 0))


def ichidami(x1, y1, x2, y2, x3, y3, x, y):
    s = yuza(x1, y1, x2, y2, x3, y3)
    s123 = yuza(x, y, x1, y1, x2, y2) + yuza(x, y, x2, y2, x3, y3) + yuza(x, y, x1, y1, x3, y3)
    return math.isclose(s, s123, abs_tol=1e-9)


print(ichidami(0, 0, 4, 0, 0, 4, 1, 1), ichidami(0, 0, 4, 0, 0, 4, 3, 3))
```

## Funksiya — funksiyaning argumenti
Kitobda eslatilgan `d/dx` kabi "yuqori tartibli" funksiyalar: hosila va integralni taxminan hisoblash.

```py
def hosila(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


print(round(hosila(lambda x: x ** 3, 2), 3))      # 3x² → 12
```
''', [
    P('def f(x):\n    return x * 2\n\n\ndef g(x):\n    return x + 3\n\n\nprint(f(g(1)), g(f(1)))', "5 8", "8 8", "5 5"),
    P('print("10" < "9", max("10", "9"))', "False 10", "True 10", "False 9"),
    P('def kv(x):\n    x = x * x\n\n\nprint(kv(4))', "16", "4", "Xato",
      why="Funksiyada `return` yoʻq — u `None` qaytaradi. Natijani qaytarish uchun `return x` kerak."),
    Q("Masalada bir hisob bir necha marta takrorlansa, nima qilish kerak?", "Uni alohida funksiyaga chiqarib, kerakli argumentlar bilan chaqirish", "Kodni nusxalab qoʻyish", "Global oʻzgaruvchidan foydalanish", "Har safar yangi oʻzgaruvchi ochish"),
    F("Toʻrtta sonning kichigi", "`kichik(n, m)` — ikki sonning kichigi; `kichik4(a, b, c, d)` — faqat `kichik` ni 3 marta chaqirib toʻrttasining kichigini topsin (kitob, 7.2, 1-masala).",
      "def kichik(n, m):\n    return n if n < m else m\n\n\ndef kichik4(a, b, c, d):\n    return kichik(kichik(a, b), kichik(c, d))",
      "kichik4(5.5, 2.25, 9, 3.75)", "kichik4(1, 1, 1, 1)", "kichik4(-3, 0, -7, 2)", "kichik(10, 9)", lv=1),
    F("Nuqta uchburchakda", "`ichidami(x1, y1, x2, y2, x3, y3, x, y)` — `(x, y)` nuqta uchburchakka (chegarasi bilan) tegishlimi? Yuzalar usuli bilan (darsdagi kabi) yoki boshqa usulda.",
      "def ichidami(x1, y1, x2, y2, x3, y3, x, y):\n    def s(ax, ay, bx, by, cx, cy):\n        return abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay)) / 2\n    return abs(s(x1, y1, x2, y2, x3, y3) - (s(x, y, x1, y1, x2, y2) + s(x, y, x2, y2, x3, y3) + s(x, y, x1, y1, x3, y3))) < 1e-9",
      "ichidami(0, 0, 4, 0, 0, 4, 1, 1)", "ichidami(0, 0, 4, 0, 0, 4, 3, 3)", "ichidami(0, 0, 4, 0, 0, 4, 2, 2)", "ichidami(0, 0, 4, 0, 0, 4, 0, 0)", lv=2),
    F("Kasrlarni qisqartirish", "`qisqart(a, b, c, d)` — `a/b` va `c/d` kasrlarni qisqarmaydigan koʻrinishga keltirib `((a', b'), (c', d'))` qaytarsin. EKUB uchun oʻz funksiyangizni yozing (7-§, 3-topshiriq).",
      "def ekub(a, b):\n    while b:\n        a, b = b, a % b\n    return a\n\n\ndef qisqart(a, b, c, d):\n    g, h = ekub(a, b), ekub(c, d)\n    return (a // g, b // g), (c // h, d // h)",
      "qisqart(6, 8, 10, 25)", "qisqart(3, 7, 9, 3)", "qisqart(100, 1000, 1, 1)", lv=1),
    F("Koʻpburchak perimetri", "`perimetr(nuqtalar)` — uchlari `[(x, y), ...]` tartibda berilgan yopiq koʻpburchak perimetri (oxirgi uch birinchisi bilan tutashadi), 3 xona. `kesma` funksiyasidan foydalaning (7-§, 4-topshiriq).",
      "import math\n\n\ndef kesma(a, b):\n    return math.hypot(b[0] - a[0], b[1] - a[1])\n\n\ndef perimetr(nuqtalar):\n    return round(sum(kesma(nuqtalar[i], nuqtalar[(i + 1) % len(nuqtalar)]) for i in range(len(nuqtalar))), 3)",
      "perimetr([(0, 0), (4, 0), (4, 3)])", "perimetr([(0, 0), (1, 0), (1, 1), (0, 1)])", "perimetr([(math.cos(k * math.pi / 5), math.sin(k * math.pi / 5)) for k in range(10)])", lv=2),
    F("Goldbax gipotezasi", "`goldbax(n)` — juft `n > 2` ni ikki tub son yigʻindisi `(p, q)` (`p ≤ q`, `p` eng kichik) koʻrinishida qaytarsin; `n` toq yoki `n ≤ 2` boʻlsa `None`. Tub sonni tekshirish uchun alohida funksiya yozing (7-§, 5-topshiriq).",
      "def tubmi(x):\n    if x < 2:\n        return False\n    d = 2\n    while d * d <= x:\n        if x % d == 0:\n            return False\n        d += 1\n    return True\n\n\ndef goldbax(n):\n    if n <= 2 or n % 2:\n        return None\n    for p in range(2, n // 2 + 1):\n        if tubmi(p) and tubmi(n - p):\n            return p, n - p",
      "goldbax(28)", "goldbax(4)", "goldbax(9)", "goldbax(1000)", lv=2),
    F("Egizak tub sonlar", "`egizaklar(n)` — `[n, 2n]` oraligʻidagi egizak tub sonlar (farqi 2 ga teng tub juftliklar) roʻyxati (8-§, 3-topshiriq).",
      "def tubmi(x):\n    return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))\n\n\ndef egizaklar(n):\n    return [(p, p + 2) for p in range(n, 2 * n - 1) if tubmi(p) and tubmi(p + 2)]",
      "egizaklar(10)", "egizaklar(1)", "egizaklar(24)", "egizaklar(100)", lv=2),
    F("Sanoq sistemalari", "`otkaz(son, q, p)` — `q`-lik sanoq sistemasida yozilgan butun sonni (satr) `p`-lik sistemaga oʻtkazsin (2 ≤ p ≤ 16, raqamlar `0-9A-F`) (8-§, 4-topshiriq asosida).",
      "def otkaz(son, q, p):\n    n = int(son, q)\n    if n == 0:\n        return '0'\n    r = ''\n    while n:\n        r = '0123456789ABCDEF'[n % p] + r\n        n //= p\n    return r",
      'otkaz("255", 10, 16)', 'otkaz("1010", 2, 10)', 'otkaz("FF", 16, 2)', 'otkaz("0", 8, 2)', 'otkaz("777", 8, 3)', lv=2),
    F("Shartli formula", "`t(x, y, z)` — agar `max(x) > 0` boʻlsa `(max(x) + max(z)) / 2`, aks holda `min(y) + max(z)` (x, y, z — roʻyxatlar) (7-§, 1-topshiriq).",
      "def t(x, y, z):\n    return (max(x) + max(z)) / 2 if max(x) > 0 else min(y) + max(z)",
      "t([1, 5, -2], [3, 4], [2, 8])", "t([-1, -5], [3, -4], [2, 8])", "t([0], [10], [0])", lv=1),
    F("Kompozitsiya", "`kompozitsiya(f, g)` — `x → f(g(x))` funksiyasini qaytarsin.",
      "def kompozitsiya(f, g):\n    return lambda x: f(g(x))",
      "kompozitsiya(abs, lambda x: x - 5)(2)", "kompozitsiya(str, len)('salom')", "kompozitsiya(lambda x: x * 2, lambda x: x + 1)(10)", lv=1),
    F("Hosila", "`hosila(f, x)` — markaziy ayirma `(f(x+h) − f(x−h)) / 2h` (`h = 1e-6`) bilan hosilaning taqribiy qiymati, 3 xona.",
      "def hosila(f, x):\n    h = 1e-6\n    return round((f(x + h) - f(x - h)) / (2 * h), 3)",
      "hosila(lambda x: x ** 3, 2)", "hosila(lambda x: 5, 7)", "hosila(__import__('math').sin, 0)", lv=2),
    F("Integral", "`integral(f, a, b, n=1000)` — trapetsiyalar usuli bilan `[a, b]` dagi aniq integralning taqribiy qiymati, 4 xona.",
      "def integral(f, a, b, n=1000):\n    h = (b - a) / n\n    s = (f(a) + f(b)) / 2 + sum(f(a + i * h) for i in range(1, n))\n    return round(s * h, 4)",
      "integral(lambda x: x * x, 0, 3)", "integral(lambda x: 1, 2, 5)", "integral(__import__('math').sin, 0, __import__('math').pi)", lv=3),
    F("Raqamli ildiz", "`ildiz(n)` — raqamlar yigʻindisini bir xonali son qolguncha qayta-qayta hisoblang (rekursiya bilan): `9875` → `29` → `11` → `2`.",
      "def ildiz(n):\n    return n if n < 10 else ildiz(sum(int(c) for c in str(n)))",
      "ildiz(9875)", "ildiz(0)", "ildiz(999999999)", lv=1),
    F("Hanoy minoralari", "`hanoy(n, a=\"A\", b=\"B\", c=\"C\")` — `n` ta diskni `a` dan `c` ga (`b` yordamida) koʻchirish yurishlari roʻyxati: `[(\"A\", \"C\"), ...]`.",
      "def hanoy(n, a='A', b='B', c='C'):\n    if n == 0:\n        return []\n    return hanoy(n - 1, a, c, b) + [(a, c)] + hanoy(n - 1, b, a, c)",
      "hanoy(1)", "hanoy(2)", "len(hanoy(10))", "hanoy(3)[:3]", lv=3),
    F("Tub koʻpaytuvchilar", "`tub_kop(n)` — `n > 1` ni tub koʻpaytuvchilarga ajratsin (oʻsish tartibida, takrorlar bilan): `360` → `[2, 2, 2, 3, 3, 5]`. Yordamchi `tubmi` funksiyasidan foydalanishingiz mumkin.",
      "def tub_kop(n):\n    r, d = [], 2\n    while d * d <= n:\n        while n % d == 0:\n            r.append(d)\n            n //= d\n        d += 1\n    if n > 1:\n        r.append(n)\n    return r",
      "tub_kop(360)", "tub_kop(97)", "tub_kop(2 ** 10)", "tub_kop(1001)", lv=1),
    L("acmp", 323),
    L("acmp", 148),
])

# ---------------------------------------------------------------- 14.7
TOPIC("am-istisnolar", "Mustahkam dasturlar (istisnolar bilan)", "Har qanday kiritishga tayyor kod yozish (kitob: 8-§)", 30, r'''
Kitobning 8-§ topshiriqlari bitta talab qoʻyadi: dastur **yuzaga kelishi mumkin boʻlgan barcha istisnoli vaziyatlarni** hisobga olsin. Ya'ni foydalanuvchi notoʻgʻri narsa kiritsa ham dastur "qulamasin".

## Nimalar xato boʻlishi mumkin?
| Vaziyat | Istisno |
|---|---|
| son oʻrniga harf | `ValueError` |
| nolga boʻlish | `ZeroDivisionError` |
| yoʻq fayl | `FileNotFoundError` |
| roʻyxatdan tashqari indeks | `IndexError` |
| yoʻq kalit | `KeyError` |
| kirish tugadi | `EOFError` |

## Yechilgan masala: kvadrat tenglama — mustahkam variant (8-§, 1-topshiriq)
```py
import math


def yech(a_s, b_s, c_s):
    try:
        a, b, c = float(a_s), float(b_s), float(c_s)
    except ValueError:
        return "Notoʻgʻri kiritish: faqat sonlar"
    if a == 0:
        if b == 0:
            return "Cheksiz koʻp yechim" if c == 0 else "Yechim yoʻq"
        return (round(-c / b, 4),)
    d = b * b - 4 * a * c
    if d < 0:
        return "Haqiqiy ildiz yoʻq"
    x1 = (-b - math.sqrt(d)) / (2 * a)
    x2 = (-b + math.sqrt(d)) / (2 * a)
    return tuple(sorted({round(x1, 4), round(x2, 4)}))


for kirish in [("1", "-3", "2"), ("0", "2", "-4"), ("1", "0", "1"), ("a", "1", "1"), ("0", "0", "0")]:
    print(kirish, "→", yech(*kirish))
```

> Avval **kiritishni** tekshiring (try/except), keyin **matematik holatlarni** (if/elif). Ikkalasi birga — mustahkam dastur.

## Oʻz istisnolaringiz (kitob, 8.2)
```py
class YoshXatosi(ValueError):
    """Yosh notoʻgʻri boʻlganda."""


def yosh_ol(s):
    yosh = int(s)                        # ValueError boʻlishi mumkin
    if not 0 <= yosh <= 150:
        raise YoshXatosi(f"Yosh 0..150 oraligʻida boʻlishi kerak, {yosh} emas")
    return yosh


for s in ["25", "abc", "-3"]:
    try:
        print("Yosh:", yosh_ol(s))
    except YoshXatosi as e:
        print("YoshXatosi:", e)
    except ValueError:
        print("Son kiriting!")
```

!> `except:` yoki `except Exception:` bilan **hamma** xatolarni yutib yubormang — kodingizdagi haqiqiy xatolar ham yashirinib qoladi. Kutilgan istisnoni aniq yozing.
''', [
    P('try:\n    print(int("12a"))\nexcept ValueError:\n    print("son emas")\nfinally:\n    print("tamom")', "12\ntamom", "son emas", "tamom"),
    P('def f(x):\n    try:\n        return 10 / x\n    except ZeroDivisionError:\n        return "cheksiz"\n\n\nprint(f(4), f(0))', "2.5 0", "2 cheksiz", "Xato"),
    P('class Mening(ValueError):\n    pass\n\n\ntry:\n    raise Mening("!")\nexcept ValueError as e:\n    print(type(e).__name__, e)', "ValueError !", "Mening", "Xato"),
    Q("`try` ichida bir nechta xato turi boʻlishi mumkin boʻlsa, toʻgʻri yondashuv qaysi?", "Har bir kutilgan istisno uchun alohida `except` yozish", "Bitta `except:` bilan hammasini ushlash", "`try` ishlatmaslik", "Xatolarni `print` bilan yashirish"),
    F("Xavfsiz boʻlish", "`bol(a, b)` — `a / b` natijasi; `b = 0` boʻlsa `\"nolga boʻlib boʻlmaydi\"`, son boʻlmagan qiymat berilsa `\"son emas\"`.",
      "def bol(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return 'nolga boʻlib boʻlmaydi'\n    except TypeError:\n        return 'son emas'",
      "bol(7, 2)", "bol(1, 0)", "bol('6', 2)", "bol(0, 5)", lv=1),
    F("Sonni oʻqish", "`son(s)` — satrni butun songa, boʻlmasa haqiqiy songa aylantirsin; ikkalasi ham boʻlmasa `None` (boʻsh joylar hisobga olinmasin).",
      "def son(s):\n    for tur in (int, float):\n        try:\n            return tur(s)\n        except ValueError:\n            pass\n    return None",
      'son("42")', 'son(" 3.5 ")', 'son("1e3")', 'son("abc")', 'son("")', lv=1),
    F("Mustahkam kvadrat tenglama", "`yech(a, b, c)` — argumentlar **satr**. Darsdagi kabi: notoʻgʻri kiritish → `\"Notoʻgʻri kiritish\"`; `a=b=c=0` → `\"Cheksiz koʻp yechim\"`; `a=b=0, c≠0` → `\"Yechim yoʻq\"`; `a=0` → chiziqli ildiz `(x,)`; `D<0` → `\"Haqiqiy ildiz yoʻq\"`; aks holda takrorsiz, oʻsish tartibidagi ildizlar korteji (4 xona) (8-§, 1-topshiriq).",
      "import math\n\n\ndef yech(a, b, c):\n    try:\n        a, b, c = float(a), float(b), float(c)\n    except ValueError:\n        return 'Notoʻgʻri kiritish'\n    if a == 0:\n        if b == 0:\n            return 'Cheksiz koʻp yechim' if c == 0 else 'Yechim yoʻq'\n        return (round(-c / b, 4),)\n    d = b * b - 4 * a * c\n    if d < 0:\n        return 'Haqiqiy ildiz yoʻq'\n    return tuple(sorted({round((-b - math.sqrt(d)) / (2 * a), 4), round((-b + math.sqrt(d)) / (2 * a), 4)}))",
      'yech("1", "-3", "2")', 'yech("0", "2", "-4")', 'yech("1", "0", "1")', 'yech("a", "1", "1")', 'yech("0", "0", "0")', 'yech("0", "0", "5")', 'yech("1", "2", "1")', lv=3),
    F("ax + bx³ = 0", "`ildizlar(a, b)` — tenglamaning haqiqiy ildizlari, oʻsish tartibida, 4 xona, roʻyxat; `a = b = 0` boʻlsa `\"cheksiz\"` (8-§, 2-topshiriq). Maslahat: `x(a + bx²) = 0`.",
      "import math\n\n\ndef ildizlar(a, b):\n    if a == 0 and b == 0:\n        return 'cheksiz'\n    r = {0.0}\n    if b != 0 and -a / b > 0:\n        k = math.sqrt(-a / b)\n        r |= {k, -k}\n    return sorted(round(x, 4) for x in r)",
      "ildizlar(-4, 1)", "ildizlar(1, 1)", "ildizlar(0, 0)", "ildizlar(3, 0)", "ildizlar(2, -8)", lv=2),
    F("Tekshiriladigan kasr", "`kasr(a, b)` — `a/b` ni qisqartirib `(surat, maxraj)` qaytarsin (maxraj musbat). `b = 0` → `ZeroDivisionError(\"maxraj nol\")`; butun son boʻlmagan argument → `TypeError(\"butun son kerak\")` (8-§, 5-topshiriq).",
      "import math\n\n\ndef kasr(a, b):\n    if not isinstance(a, int) or not isinstance(b, int):\n        raise TypeError('butun son kerak')\n    if b == 0:\n        raise ZeroDivisionError('maxraj nol')\n    g = math.gcd(a, b)\n    if b < 0:\n        g = -g\n    return a // g, b // g",
      "kasr(6, 8)", "kasr(3, -9)", "kasr(1, 0)", "kasr(1.5, 2)", "kasr(0, 7)", lv=2),
    F("Yosh xatosi", "`YoshXatosi` istisnosini (`ValueError` dan meros) yarating. `yosh(s)` — satrdan butun son olsin (oʻtmasa `ValueError` oʻz holicha chiqsin); `0..150` dan tashqarida boʻlsa `YoshXatosi` koʻtarsin.",
      "class YoshXatosi(ValueError):\n    pass\n\n\ndef yosh(s):\n    y = int(s)\n    if not 0 <= y <= 150:\n        raise YoshXatosi(f'notoʻgʻri yosh: {y}')\n    return y",
      'yosh("25")', 'yosh("200")', 'yosh("abc")', 'issubclass(YoshXatosi, ValueError)', lv=2),
    F("Sanoq sistemasi tekshiruvi", "`tekshir(son, asos)` — `son` (satr) `asos` sanoq sistemasida toʻgʻri yozilganmi? Toʻgʻri boʻlsa oʻnlik qiymatini, aks holda `\"X sistemada notoʻgʻri son\"` (X — asos) qaytarsin. `asos` 2..36 dan tashqarida boʻlsa ham shu xabar.",
      "def tekshir(son, asos):\n    try:\n        return int(son, asos)\n    except ValueError:\n        return f'{asos} sistemada notoʻgʻri son'",
      'tekshir("1011", 2)', 'tekshir("1021", 2)', 'tekshir("ff", 16)', 'tekshir("12", 40)', lv=1),
    F("Toza oʻrtacha", "`ortacha(qatorlar)` — satrlar roʻyxatidan sonlarni oʻqib (notoʻgʻrilarini tashlab) `(oʻrtacha 2 xona yoki None, xatolar_soni)` qaytarsin.",
      "def ortacha(qatorlar):\n    sonlar, xato = [], 0\n    for q in qatorlar:\n        try:\n            sonlar.append(float(q))\n        except ValueError:\n            xato += 1\n    return (round(sum(sonlar) / len(sonlar), 2) if sonlar else None), xato",
      'ortacha(["5", "4", "x", "3.5", ""])', 'ortacha([])', 'ortacha(["a", "b"])', lv=1),
    F("Faylni oʻqish", "`oqi(nom)` — fayl mazmunini qaytarsin; fayl yoʻq boʻlsa `\"Fayl topilmadi: NOM\"`. `ruyhat.txt` tayyor.",
      "def oqi(nom):\n    try:\n        with open(nom, encoding='utf-8') as f:\n            return f.read()\n    except FileNotFoundError:\n        return f'Fayl topilmadi: {nom}'",
      'oqi("ruyhat.txt")', 'oqi("yoq.txt")', 'len(oqi("ruyhat.txt").split())', lv=1, files={"ruyhat.txt": "Abdullayev\nKarimova\nToshmatov\n"}),
    F("Qayta urinish", "`urin(func, n)` — `func()` ni `n` martagacha chaqirsin; xatosiz ishlasa natijasini qaytarsin, `n` urinishda ham xato boʻlsa oxirgi xatoni qayta koʻtarsin.",
      "def urin(func, n):\n    xato = None\n    for _ in range(n):\n        try:\n            return func()\n        except Exception as e:\n            xato = e\n    raise xato",
      "(it := iter([0, 0, 5]), urin(lambda: 10 / next(it), 3))[-1]", "(it := iter([0, 0, 5]), urin(lambda: 10 / next(it), 2))[-1]", "urin(lambda: 'ok', 1)", lv=3),
    F("Bankomat", "`Bankomat(balans)`: `yech(summa)` — summa musbat boʻlmasa `ValueError`, balansdan oshsa `MablagYetarliEmas` (siz yaratadigan, `Exception` dan meros) koʻtarsin, aks holda balansni kamaytirib yangi balansni qaytarsin.",
      "class MablagYetarliEmas(Exception):\n    pass\n\n\nclass Bankomat:\n    def __init__(self, balans):\n        self.balans = balans\n\n    def yech(self, summa):\n        if summa <= 0:\n            raise ValueError('summa musbat boʻlsin')\n        if summa > self.balans:\n            raise MablagYetarliEmas(f'balans: {self.balans}')\n        self.balans -= summa\n        return self.balans",
      "Bankomat(500).yech(200)", "Bankomat(100).yech(150)", "Bankomat(100).yech(-5)", "(b := Bankomat(300), b.yech(100), b.yech(100), b.balans)[-1]", lv=2),
    F("JSON ni xavfsiz oʻqish", "`json_ol(matn)` — JSON matnni lugʻatga aylantirsin; xato boʻlsa `{\"xato\": XatoTuriNomi}` qaytarsin.",
      "import json\n\n\ndef json_ol(matn):\n    try:\n        return json.loads(matn)\n    except json.JSONDecodeError as e:\n        return {'xato': type(e).__name__}",
      'json_ol(\'{"a": 1}\')', "json_ol('{a: 1}')", "json_ol('')", lv=1),
    F("Xavfsiz indeks", "`ol(royxat, i, standart=None)` — `royxat[i]` ni qaytarsin; indeks chegaradan tashqarida (`IndexError`) yoki butun son emas (`TypeError`) boʻlsa `standart` qaytsin.",
      "def ol(royxat, i, standart=None):\n    try:\n        return royxat[i]\n    except (IndexError, TypeError):\n        return standart",
      "ol([10, 20, 30], 1)", "ol([10, 20, 30], 5)", "ol([10, 20, 30], -1)", "ol([1], 'a', 0)", "ol([], 0, 'boʻsh')", lv=1),
    PR("Toʻgʻri son kiritilguncha", "Kirishda bir necha qator. Birinchi **musbat butun son** kelguncha qatorlarni oʻqing. Natija: `son` va `xato kiritishlar soni` bitta qatorda (son boʻlmagan va musbat boʻlmagan qatorlar xato hisoblanadi).",
      "xato = 0\nwhile True:\n    s = input()\n    try:\n        n = int(s)\n    except ValueError:\n        xato += 1\n        continue\n    if n > 0:\n        break\n    xato += 1\nprint(n, xato)", "abc\n-5\n3.5\n7", "42", "0\n0\nbir\n1", lv=2),
    L("docs", "py-errors"),
    L("acmp", 109),
])
