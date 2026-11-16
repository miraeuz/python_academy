from dsl import TOPIC, P, Q, F, PR, L

# Appended to section 10 (Standart kutubxona) — based on M. Aripov, N. Otahanov
# "Python dasturlash tili": §12 itertools, §13 decimal, §17 calendar/timeit, §20 hashlib, §21 pickle/shelve.

TAYYORLA_PKL = {"tayyorla.py": '''import pickle


def yoz(nom, obyekt):
    """Mashq uchun: obyektni pickle fayliga yozib qoʻyadi."""
    with open(nom, "wb") as f:
        pickle.dump(obyekt, f)
'''}

MATN_FAYL = {"maqola.txt": "Python — sodda va kuchli dasturlash tili.\nU 1991-yilda chiqqan.\n"}

# ---------------------------------------------------------------- 10.16
TOPIC("itertools", "itertools: kombinatorika va iteratorlar", "count, cycle, chain, product, permutations, combinations, groupby…", 25, r'''
`itertools` moduli ketma-ketliklardan **yangi ketma-ketliklar** yasaydigan tayyor "gʻishtlar" toʻplami. Ular elementlarni bittadan, kerak boʻlganda hosil qiladi — shuning uchun hatto cheksiz ketma-ketliklar ham xotirani toʻldirmaydi.

## Cheksiz iteratorlar
```py
import itertools

for i in itertools.count(10, 5):        # 10, 15, 20, ...
    if i > 30:
        break
    print(i, end=" ")
print()

ranglar = itertools.cycle(["🔴", "🟡", "🟢"])   # aylanib yuradi
print([next(ranglar) for _ in range(7)])
print(list(itertools.repeat("ha", 3)))
```

> Cheksiz iteratorni `list()` qilmang — dastur toʻxtamaydi! `islice` yoki `break` bilan cheklang.

## Kombinatorika
| Funksiya | Nima beradi | `"ABC"`, 2 uchun soni |
|---|---|---|
| `product(a, b)` | barcha juftliklar (Dekart koʻpaytma) | 9 (`repeat=2`) |
| `permutations(s, 2)` | tartib muhim, takrorsiz | 6 |
| `combinations(s, 2)` | tartib muhim emas, takrorsiz | 3 |
| `combinations_with_replacement(s, 2)` | tartib muhim emas, takror bor | 6 |

```py
from itertools import combinations, combinations_with_replacement, permutations, product

print(["".join(p) for p in permutations("ABC", 2)])
print(["".join(c) for c in combinations("ABC", 2)])
print(["".join(c) for c in combinations_with_replacement("ABC", 2)])
print(len(list(product("01", repeat=3))), "ta ikkilik kod")
```

**Kitobdagi masala:** matnning takrorlanmas belgilaridan N tadan barcha kombinatsiyalar:

```py
from itertools import combinations

matn, n = "salom", 2
belgilar = sorted(set(matn))
print(belgilar)
print(["".join(k) for k in combinations(belgilar, n)])
```

## Ketma-ketliklarni ulash va kesish
```py
from itertools import chain, compress, dropwhile, islice, takewhile, zip_longest

print(list(chain([1, 2], (3, 4), "ab")))
print(list(islice(range(100), 5, 50, 10)))
print(list(takewhile(lambda x: x < 5, [1, 3, 6, 2])))   # shart buzilguncha olish
print(list(dropwhile(lambda x: x < 5, [1, 3, 6, 2])))   # shart buzilguncha tashlash
print(list(compress("ABCDE", [1, 0, 1, 0, 1])))         # maska boʻyicha
print(list(zip_longest("abc", "xy", fillvalue="-")))
```

## Toʻplash va guruhlash
```py
import operator
from itertools import accumulate, groupby, pairwise

print(list(accumulate([3, 1, 4, 1, 5])))                 # yugurma yigʻindi
print(list(accumulate([3, 1, 4, 1, 5], max)))            # shu paytgacha eng kattasi
print(list(accumulate([1, 2, 3, 4], operator.mul)))      # faktoriallar
print([(k, len(list(g))) for k, g in groupby("aaabccdd")])
print(list(pairwise([10, 13, 19])))                       # qoʻshni juftliklar
```

!> `groupby` faqat **yonma-yon** turgan bir xil elementlarni guruhlaydi. Butun roʻyxat boʻyicha guruhlash uchun avval `sorted()` qiling.
''', [
    P('import itertools\nprint(list(itertools.islice(itertools.count(1, 3), 4)))', "[1, 2, 3, 4]", "[1, 3, 5, 7]", "[3, 6, 9, 12]"),
    P('from itertools import permutations\nprint(len(list(permutations("abcd", 2))))', "6", "16", "24"),
    P('from itertools import combinations\nprint(len(list(combinations(range(5), 3))))', "60", "15", "125"),
    P('from itertools import chain\nprint(list(chain("ab", [1])))', "['ab', 1]", "['a', 'b', '1']", "Xato"),
    P('from itertools import accumulate\nprint(list(accumulate([2, 2, 2])))', "[2, 2, 2]", "[2, 4, 8]", "6"),
    P('from itertools import groupby\nprint(["".join(g) for k, g in groupby("aabaa")])', "['aaaa', 'b']", "['aa', 'b']", "['a', 'b']"),
    P('from itertools import product\nprint(len(list(product("AB", "123", repeat=2))))', "6", "12", "Xato", lv=2,
      why="`repeat=2` — butun koʻpaytma ikki marta: (2·3)² = 36 ta kortej."),
    Q("Tartib muhim **boʻlmagan** va element takrorlanmaydigan tanlovlar qaysi funksiya bilan olinadi?", "`combinations`", "`permutations`", "`product`", "`combinations_with_replacement`"),
    Q("`groupby` dan toʻgʻri natija olish uchun odatda nima qilinadi?", "Elementlar avval kalit boʻyicha saralanadi", "Roʻyxat teskari aylantiriladi", "`set()` ga aylantiriladi", "Hech narsa — har doim toʻgʻri ishlaydi"),
    F("Takrorlanmas kombinatsiyalar", "`kombinatsiyalar(matn, n)` — matnning **takrorlanmas** belgilarini alifbo boʻyicha saralab, ulardan `n` tadan barcha kombinatsiyalarni satr koʻrinishida qaytarsin (kitobdagi 12-§, 1-topshiriq).",
      "from itertools import combinations\n\n\ndef kombinatsiyalar(matn, n):\n    return [''.join(k) for k in combinations(sorted(set(matn)), n)]",
      'kombinatsiyalar("salom", 2)', 'kombinatsiyalar("aab", 2)', 'kombinatsiyalar("abc", 4)', 'kombinatsiyalar("python", 5)', lv=1),
    F("K dan koʻpmi?", "`kopmi(matn, n, k)` — matn **belgilaridan** (oʻrinlari boʻyicha, takrorlar ham alohida) `n` tadan tuzilgan barcha kombinatsiyalar soni `k` dan kattami? (12-§, 2-topshiriq).",
      "from itertools import combinations\n\n\ndef kopmi(matn, n, k):\n    return sum(1 for _ in combinations(matn, n)) > k",
      'kopmi("salom", 2, 9)', 'kopmi("salom", 2, 10)', 'kopmi("abcdef", 3, 19)', 'kopmi("ab", 3, 0)'),
    F("Mos juftliklar", "`juftlar(a, b)` — ikki matnning mos belgilaridan kortejlar roʻyxati; biri qisqa boʻlsa yetishmagan joyga `\"-\"` qoʻyilsin (12-§, 3-topshiriq).",
      "from itertools import zip_longest\n\n\ndef juftlar(a, b):\n    return list(zip_longest(a, b, fillvalue='-'))",
      'juftlar("abc", "xy")', 'juftlar("", "ok")', 'juftlar("12", "34")', lv=1),
    F("C dan kichiklar", "`kichiklar(a, b, c)` — `a` va `b` ning mos belgilaridan kortejlar quring (qisqasigacha), ularning barcha elementlaridan `c` belgisidan kichiklarini (kelish tartibida) va ularning sonini `(roʻyxat, soni)` qilib qaytaring (12-§, 4-topshiriq).",
      "from itertools import chain\n\n\ndef kichiklar(a, b, c):\n    r = [x for x in chain.from_iterable(zip(a, b)) if x < c]\n    return r, len(r)",
      'kichiklar("dars", "kitob", "k")', 'kichiklar("abc", "xyz", "b")', 'kichiklar("", "a", "z")', lv=2),
    F("Barcha kodlar", "`kodlar(belgilar, n)` — `belgilar` dan uzunligi `n` boʻlgan barcha satrlar (`product`, `repeat=n`) alifbo tartibida.",
      "from itertools import product\n\n\ndef kodlar(belgilar, n):\n    return sorted(''.join(p) for p in product(belgilar, repeat=n))",
      'kodlar("01", 3)', 'len(kodlar("0123456789", 4))', 'kodlar("ab", 1)', lv=1),
    F("Yugurma koʻrsatkichlar", "`yugurma(sonlar)` — `(yigʻindilar, maksimumlar)`: har bir qadamgacha boʻlgan yigʻindi va shu paytgacha eng katta qiymat (`accumulate` bilan).",
      "from itertools import accumulate\n\n\ndef yugurma(sonlar):\n    return list(accumulate(sonlar)), list(accumulate(sonlar, max))",
      "yugurma([3, 1, 4, 1, 5])", "yugurma([])", "yugurma([-2, -5, 0])"),
    F("Siqish (RLE)", "`siq(matn)` — ketma-ket bir xil belgilarni `belgi + soni` bilan siqsin: `\"aaabcc\"` → `\"a3b1c2\"` (`groupby` bilan).",
      "from itertools import groupby\n\n\ndef siq(matn):\n    return ''.join(f'{k}{len(list(g))}' for k, g in groupby(matn))",
      'siq("aaabcc")', 'siq("")', 'siq("abc")', 'siq("zzzzzzzzzzzz")', lv=2),
    F("Harakatlanuvchi oʻrtacha", "`oyna(sonlar, k)` — har bir `k` uzunlikdagi ketma oyna oʻrtachasi (2 xona) roʻyxati. `k` roʻyxatdan uzun boʻlsa — boʻsh roʻyxat.",
      "from itertools import islice\n\n\ndef oyna(sonlar, k):\n    return [round(sum(islice(sonlar, i, i + k)) / k, 2) for i in range(len(sonlar) - k + 1)]",
      "oyna([1, 2, 3, 4, 5], 3)", "oyna([10, 20], 3)", "oyna([5, 7, 9, 2], 2)", lv=2),
    L("docs", "py-itertools"),
    L("lc", "combinations", note="`itertools.combinations` bilan bir qatorda, keyin — rekursiya bilan."),
    L("lc", "letter-combinations-of-a-phone-number", note="`product` ning klassik qoʻllanishi."),
])

# ---------------------------------------------------------------- 10.17
TOPIC("decimal-fractions", "Aniq hisob: decimal va fractions", "float xatolari, pul hisobi va oddiy kasrlar", 25, r'''
`float` sonlar kompyuterda **ikkilik** koʻrinishda saqlanadi, shuning uchun `0.1` kabi oʻnli kasrlar aniq ifodalanmaydi:

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(round(2.675, 2))        # 2.68 kutgan edik...
```

Bu xato kichik, lekin **pul**, hisob-kitob va taqqoslashda katta muammo boʻladi. Python ikkita aniq yechim beradi.

## 1. decimal — aniq oʻnli sonlar
```py
from decimal import ROUND_HALF_UP, Decimal

print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))
narx = Decimal("2.675")
print(narx.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))   # maktabdagi yaxlitlash
```

!> `Decimal` ni **satrdan** yarating: `Decimal(0.1)` float xatosini ham "aniq" koʻchirib oladi → `0.1000000000000000055511151231257827...`

Aniqlikni (`prec` — umumiy raqamlar soni) sozlash mumkin:

```py
from decimal import Decimal, getcontext, localcontext

print(Decimal(1) / Decimal(7))
with localcontext() as ctx:
    ctx.prec = 50
    print(Decimal(1) / Decimal(7))
print(getcontext().prec)
```

**Pul hisobi** — QQS va chegirma:

```py
from decimal import ROUND_HALF_UP, Decimal

TIYIN = Decimal("0.01")
narx = Decimal("19990.50")
qqs = (narx * Decimal("0.12")).quantize(TIYIN, ROUND_HALF_UP)
print("QQS:", qqs)
print("Jami:", narx + qqs)
```

## 2. fractions — oddiy kasrlar
`Fraction(a, b)` — surat va maxrajni saqlaydi va avtomatik qisqartiradi. Kitobdagi 13-§ topshiriqlari (kasrlarni taqqoslash, qoʻshish) bilan juda qulay:

```py
from fractions import Fraction

a = Fraction(1, 2)
b = Fraction(1, 3)
print(a + b, a * b, a / b)
print(Fraction(6, 8))                      # avtomatik qisqaradi
print(Fraction(2, 4) == Fraction(3, 6))     # kasrlar tengmi?
print(Fraction("0.75"), Fraction(3.5))
print(float(Fraction(22, 7)))
```

`limit_denominator` — oʻnli sonning eng yaxshi oddiy kasr yaqinlashuvi:

```py
import math
from fractions import Fraction

print(Fraction(math.pi).limit_denominator(10))
print(Fraction(math.pi).limit_denominator(1000))
```

## 3. Float bilan taqqoslash: math.isclose
Agar float ishlatsangiz, `==` emas, **yaqinlikni** tekshiring (kitobdagi 2.2-boʻlim):

```py
import math

print(math.isclose(0.1 + 0.2, 0.3))
print(abs((0.1 + 0.2) - 0.3) < 1e-9)
```

| Qachon | Nima |
|---|---|
| ilmiy hisob, tezlik muhim | `float` (+ `math.isclose`) |
| pul, buxgalteriya | `Decimal` |
| aniq kasrlar, matematika | `Fraction` |
''', [
    P('print(0.1 * 3 == 0.3)', "True", "0.3", "Xato"),
    P('from decimal import Decimal\nprint(Decimal("1.10") + Decimal("2.205"))', "3.3", "3.31", "3.3050"),
    P('from fractions import Fraction\nprint(Fraction(10, 4))', "2.5", "10/4", "5/2.0"),
    P('from fractions import Fraction\nprint(Fraction(1, 3) + Fraction(1, 6))', "2/9", "0.5", "1/3"),
    P('from decimal import ROUND_HALF_UP, Decimal\nprint(Decimal("7.5").quantize(Decimal("1"), ROUND_HALF_UP), round(7.5), round(6.5))', "8 8 7", "7 7 6", "8 7 6"),
    P('import math\nprint(math.isclose(1.0, 1.0000000001))', "False", "1.0", "Xato"),
    P('from decimal import Decimal\nprint(Decimal(0.5), Decimal("0.1") * 3)', "0.5 0.30", "Xato", "0.500 0.3", lv=2,
      why="`0.5` ikkilikda aniq ifodalanadi, shuning uchun `Decimal(0.5)` toza chiqadi. `0.1` esa yoʻq — uni doim satrdan yarating."),
    Q("Pul summalarini hisoblash uchun qaysi tur eng toʻgʻri?", "`decimal.Decimal` (satrdan yaratilgan)", "`float`", "`int` ni 3 ga boʻlib", "`complex`"),
    Q("`round(2.5)` nega `2` qaytaradi?", "Python \"bankir yaxlitlashi\"dan foydalanadi: .5 da eng yaqin **juft** songa", "Bu Python xatosi", "float 2.5 ni aniq saqlay olmaydi", "round faqat pastga yaxlitlaydi"),
    F("Kasrlar tengmi?", "`tengmi(a, b, c, d)` — `a/b` va `c/d` kasrlar tengmi? (13-§, 1-topshiriq; `Fraction` bilan, float xatosiz).",
      "from fractions import Fraction\n\n\ndef tengmi(a, b, c, d):\n    return Fraction(a, b) == Fraction(c, d)",
      "tengmi(2, 4, 3, 6)", "tengmi(1, 3, 33, 100)", "tengmi(10, 1, 20, 2)", "tengmi(1, 0, 1, 1)", lv=1),
    F("Kasrlarni qoʻshish", "`qosh(a, b, c, d)` — `a/b + c/d` ni qisqarmaydigan kasr satri sifatida qaytarsin (`\"5/6\"`; butun boʻlsa `\"2\"`).",
      "from fractions import Fraction\n\n\ndef qosh(a, b, c, d):\n    return str(Fraction(a, b) + Fraction(c, d))",
      "qosh(1, 2, 1, 3)", "qosh(1, 2, 1, 2)", "qosh(3, 4, -1, 4)", "qosh(7, 10, 2, 5)", lv=1),
    F("Formulani tekshirish", "`formula_toʻgʻrimi`: `tekshir(a, b, c, d)` — kitobdagi `a/b − c/d = (ad − bc)/(bd)` ayniyatini `Fraction` bilan tekshirib, `(chap, oʻng, teng)` kortejini qaytarsin (chap va oʻng — satr).",
      "from fractions import Fraction\n\n\ndef tekshir(a, b, c, d):\n    chap = Fraction(a, b) - Fraction(c, d)\n    ong = Fraction(a * d - b * c, b * d)\n    return str(chap), str(ong), chap == ong",
      "tekshir(1, 2, 1, 3)", "tekshir(3, 4, 3, 4)", "tekshir(5, 6, 7, 8)", lv=2),
    F("Foiz hisobi", "`foiz(summa, f)` — `summa` (satr) ning `f` foizini (satr yoki son) hisoblab, tiyingacha `ROUND_HALF_UP` bilan yaxlitlangan satr qaytarsin.",
      "from decimal import ROUND_HALF_UP, Decimal\n\n\ndef foiz(summa, f):\n    r = Decimal(summa) * Decimal(str(f)) / 100\n    return str(r.quantize(Decimal('0.01'), ROUND_HALF_UP))",
      'foiz("19990.50", 12)', 'foiz("100", "15.5")', 'foiz("0.05", 50)', 'foiz("1234.565", 100)'),
    F("Chek jami", "`chek(narxlar)` — satr koʻrinishidagi narxlar yigʻindisini `Decimal` bilan hisoblab satr qaytarsin; `float` bilan qoʻshilganda chiqadigan xatoni koʻring.",
      "from decimal import Decimal\n\n\ndef chek(narxlar):\n    return str(sum((Decimal(n) for n in narxlar), Decimal('0')))",
      'chek(["0.10", "0.20", "0.30"])', "chek([])", 'chek(["1999.99", "0.01", "-500"])', lv=1),
    F("Oʻnlidan oddiy kasrga", "`kasrga(x)` — oʻnli son satrini qisqarmaydigan oddiy kasr satriga aylantirsin: `\"0.75\"` → `\"3/4\"`, `\"2.5\"` → `\"5/2\"`.",
      "from fractions import Fraction\n\n\ndef kasrga(x):\n    return str(Fraction(x))",
      'kasrga("0.75")', 'kasrga("2.5")', 'kasrga("0.125")', 'kasrga("3")'),
    F("Yaqinlashuv", "`yaqin_kasr(x, maxraj)` — `x` float sonining maxraji `maxraj` dan oshmaydigan eng yaxshi kasr yaqinlashuvini satr qilib qaytarsin (`limit_denominator`).",
      "from fractions import Fraction\n\n\ndef yaqin_kasr(x, maxraj):\n    return str(Fraction(x).limit_denominator(maxraj))",
      "yaqin_kasr(3.14159265, 10)", "yaqin_kasr(3.14159265, 1000)", "yaqin_kasr(0.3333, 10)", "yaqin_kasr(1.414213562, 100)", lv=2),
    F("Toʻlov grafigi", "`grafik(summa, oylar)` — `summa` (satr) ni `oylar` ga teng boʻlib, har oylik toʻlovlar roʻyxatini (satrlar, 2 xona) qaytarsin; yaxlitlashdan qolgan tiyinlar **oxirgi** toʻlovga qoʻshilsin — yigʻindi `summa` ga aniq teng boʻlsin.",
      "from decimal import ROUND_DOWN, Decimal\n\n\ndef grafik(summa, oylar):\n    s = Decimal(summa)\n    har = (s / oylar).quantize(Decimal('0.01'), ROUND_DOWN)\n    r = [har] * (oylar - 1) + [s - har * (oylar - 1)]\n    return [str(x) for x in r]",
      'grafik("100", 3)', 'grafik("1000000", 12)', 'grafik("0.05", 2)', lv=3),
    L("docs", "py-decimal"),
    L("docs", "py-floatingpoint"),
    L("lc", "fraction-addition-and-subtraction", note="Kasrlar bilan amallar — `fractions.Fraction` bilan tekshiring."),
])

# ---------------------------------------------------------------- 10.18
TOPIC("calendar-timeit", "Taqvim, vaqt va kod tezligi", "calendar, time va timeit modullari", 20, r'''
Sana-vaqt bilan ishlashning asosiy qismini 10.8-mavzuda (`datetime`) koʻrdik. Bu mavzu kitobning 17-§ dagi qolgan uchta modulni oʻrgatadi: **calendar**, **time** va **timeit**.

## calendar — taqvimlar
```py
import calendar

print(calendar.month(2026, 10))
print(calendar.isleap(2024), calendar.isleap(2026))
print(calendar.leapdays(2000, 2030))            # [2000, 2030) oraligʻidagi kabisa yillar
boshi, kunlar = calendar.monthrange(2024, 2)    # (birinchi kun haftaning qaysi kuni, kunlar soni)
print(int(boshi), kunlar)
```

Hafta kunlari `0` (dushanba) dan `6` (yakshanba) gacha raqamlanadi:

```py
import calendar

KUNLAR = ["dushanba", "seshanba", "chorshanba", "payshanba", "juma", "shanba", "yakshanba"]
print(KUNLAR[calendar.weekday(1991, 9, 1)])     # Mustaqillik kuni
for hafta in calendar.monthcalendar(2026, 2)[:2]:
    print(hafta)                                # 0 — boshqa oyning kuni
```

## time — soniyalar va vaqt oʻlchash
```py
import time

t = time.time()                    # 1970-yil 1-yanvardan beri oʻtgan soniyalar
print(t > 1_700_000_000)
st = time.gmtime(0)                # davr boshi (UTC)
print(st.tm_year, st.tm_mon, st.tm_mday)
print(time.strftime("%Y-%m-%d %H:%M", time.gmtime(86400 * 365)))
```

Soniyalarni soat-daqiqaga aylantirish — `divmod` ning klassik qoʻllanishi:

```py
s = 7385
soat, qoldiq = divmod(s, 3600)
daqiqa, soniya = divmod(qoldiq, 60)
print(f"{soat:02d}:{daqiqa:02d}:{soniya:02d}")
```

## timeit — qaysi kod tezroq?
`timeit` kodni koʻp marta ishlatib, vaqtni ishonchli oʻlchaydi. Ikkita usulni solishtiraylik:

```py norun
import timeit

t1 = timeit.timeit("[x * x for x in range(1000)]", number=1000)
t2 = timeit.timeit("list(map(lambda x: x * x, range(1000)))", number=1000)
print(f"comprehension: {t1:.3f} s, map+lambda: {t2:.3f} s")
```

> Natija har kompyuterda farq qiladi — shuning uchun bu misol namuna sifatida berilgan. Uni «Kod maydoni»da oʻzingiz ishga tushirib koʻring!

Kichik bloklarni oʻlchash uchun `time.perf_counter()` ham qulay:

```py
import time

boshi = time.perf_counter()
natija = sum(i * i for i in range(10000))
otdi = time.perf_counter() - boshi
print(natija, otdi >= 0)
```

!> `time.sleep(1)` dasturni 1 soniya toʻxtatadi — buni foydalanuvchi interfeysida ehtiyotkorlik bilan ishlating.
''', [
    P('import calendar\nprint(calendar.isleap(1900), calendar.isleap(2000))', "True True", "False False", "True False",
      why="100 ga boʻlinadigan yillar kabisa emas, lekin 400 ga boʻlinsa — kabisa. 1900 — yoʻq, 2000 — ha."),
    P('import calendar\nprint(calendar.monthrange(2026, 4)[1])', "31", "28", "4"),
    P('import calendar\nprint(calendar.weekday(2026, 10, 30))', "5", "30", "Friday"),
    P('print(divmod(3725, 60))', "(5, 62)", "62.083", "62 5"),
    P('import time\nprint(time.gmtime(0).tm_year)', "0", "1900", "2026"),
    P('import calendar\nprint(calendar.leapdays(2020, 2025))', "1", "5", "4"),
    P('import calendar\nprint(sum(1 for h in calendar.monthcalendar(2026, 2) for d in h if d))', "29", "30", "4", lv=2),
    Q("`timeit` nima uchun kerak?", "Kod boʻlagining bajarilish vaqtini koʻp marta ishga tushirib ishonchli oʻlchash uchun", "Joriy sanani olish uchun", "Dasturni toʻxtatib turish uchun", "Taqvim chizish uchun"),
    Q("`calendar.weekday(y, m, d)` qaytargan `0` qaysi kun?", "Dushanba", "Yakshanba", "Shanba", "Oyning birinchi kuni"),
    F("Hafta kuni", "`hafta_kuni(k, o, y)` — kun, oy, yil boʻyicha hafta kunining oʻzbekcha nomi (`\"dushanba\"` ... `\"yakshanba\"`) (17-§, 4-topshiriq).",
      "import calendar\n\nKUNLAR = ['dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba', 'yakshanba']\n\n\ndef hafta_kuni(k, o, y):\n    return KUNLAR[calendar.weekday(y, o, k)]",
      "hafta_kuni(1, 9, 1991)", "hafta_kuni(30, 10, 2026)", "hafta_kuni(1, 1, 2000)", "hafta_kuni(31, 2, 2026)", lv=1),
    F("Oydagi kunlar", "`kunlar(y, m)` — `y` yil `m` oyida necha kun bor (`calendar.monthrange`).",
      "import calendar\n\n\ndef kunlar(y, m):\n    return calendar.monthrange(y, m)[1]",
      "kunlar(2024, 2)", "kunlar(2026, 2)", "kunlar(2026, 12)", "kunlar(1900, 2)", lv=1),
    F("Ish kunlari", "`ish_kunlari(y, m)` — oydagi dushanba–juma kunlari soni.",
      "import calendar\n\n\ndef ish_kunlari(y, m):\n    return sum(1 for d in range(1, calendar.monthrange(y, m)[1] + 1) if calendar.weekday(y, m, d) < 5)",
      "ish_kunlari(2026, 10)", "ish_kunlari(2026, 2)", "ish_kunlari(2024, 12)"),
    F("13-juma", "`juma13(y)` — yilning qaysi oylarida 13-sana jumaga toʻgʻri keladi (oy raqamlari roʻyxati).",
      "import calendar\n\n\ndef juma13(y):\n    return [m for m in range(1, 13) if calendar.weekday(y, m, 13) == 4]",
      "juma13(2026)", "juma13(2024)", "juma13(2015)", lv=2),
    F("Kabisa yillar", "`kabisa(y1, y2)` — `[y1, y2]` (ikkala chegara ham kiradi) oraligʻidagi kabisa yillar roʻyxati.",
      "import calendar\n\n\ndef kabisa(y1, y2):\n    return [y for y in range(y1, y2 + 1) if calendar.isleap(y)]",
      "kabisa(1896, 1912)", "kabisa(2021, 2023)", "kabisa(2000, 2000)", lv=1),
    F("Soniyalarni oʻqish", "`oqi(s)` — soniyalarni `\"X kun Y soat Z daqiqa W soniya\"` matniga aylantirsin; nol boʻlgan qismlar yozilmasin, hammasi nol boʻlsa `\"0 soniya\"`.",
      "def oqi(s):\n    qism = []\n    for nom, n in (('kun', 86400), ('soat', 3600), ('daqiqa', 60), ('soniya', 1)):\n        q, s = divmod(s, n)\n        if q:\n            qism.append(f'{q} {nom}')\n    return ' '.join(qism) or '0 soniya'",
      "oqi(7385)", "oqi(0)", "oqi(90061)", "oqi(60)", lv=2),
    F("Tushlikkacha", "`tushlikkacha(soat, daqiqa)` — joriy vaqtdan 12:00 dagi tushlikkacha necha daqiqa qolgan; tushlik bugun oʻtib ketgan boʻlsa — **ertangi** tushlikkacha (17-§, 3-topshiriq).",
      "def tushlikkacha(soat, daqiqa):\n    hozir = soat * 60 + daqiqa\n    return (12 * 60 - hozir) % (24 * 60)",
      "tushlikkacha(9, 30)", "tushlikkacha(12, 0)", "tushlikkacha(13, 15)", "tushlikkacha(0, 0)", lv=1),
    F("Taqvim satri", "`hafta_satri(y, m, n)` — `calendar.monthcalendar` dagi `n`-hafta (0 dan) ni `\" 1  2  3\"` kabi matnga aylantirsin: har kun 2 belgili joyda, kunlar bitta boʻsh joy bilan ajratilsin, `0` lar (boshqa oy) — ikki boʻsh joy.",
      "import calendar\n\n\ndef hafta_satri(y, m, n):\n    h = calendar.monthcalendar(y, m)[n]\n    return ' '.join(f'{d:2d}' if d else '  ' for d in h)",
      "hafta_satri(2026, 10, 0)", "hafta_satri(2026, 10, 1)", "hafta_satri(2026, 2, 3)", lv=3),
    L("docs", "py-calendar"),
    L("docs", "py-timeit"),
    L("lc", "day-of-the-week"),
])

# ---------------------------------------------------------------- 10.19
TOPIC("hashlib", "Xesh va dayjestlar (hashlib)", "md5, sha256, shake, blake2 va xavfsiz parol saqlash", 25, r'''
**Xesh-funksiya** istalgan uzunlikdagi maʼlumotdan **qatʼiy uzunlikdagi** "barmoq izi" (dayjest) yasaydi. Yaxshi xesh-funksiya:

- bir xil maʼlumot uchun har doim **bir xil** natija beradi;
- tez hisoblanadi;
- natijadan maʼlumotni **qaytarib boʻlmaydi**;
- kichkina oʻzgarish natijani butunlay oʻzgartiradi.

```py
import hashlib

for matn in ["Python", "python", "Python!"]:
    print(f"{matn:<8}", hashlib.sha256(matn.encode()).hexdigest()[:24])
```

!> Xeshlash — **shifrlash emas**. Shifrlangan matnni kalit bilan ochish mumkin, xeshdan esa asl matnni qaytarib boʻlmaydi. Shuning uchun xesh parol saqlash, fayl butunligini tekshirish va maʼlumotni solishtirish uchun ishlatiladi.

## Algoritmlar
```py
import hashlib

xabar = "Python tili maʼlumotlar xavfsizligini taʼminlaydi".encode()
for nom in ["md5", "sha1", "sha256", "sha512"]:
    h = hashlib.new(nom, xabar)
    print(f"{nom:<7} {h.digest_size * 8:>3} bit  {h.hexdigest()[:16]}…")
```

| Algoritm | Holati |
|---|---|
| `md5`, `sha1` | eskirgan — faqat fayl nazorat summasi uchun |
| `sha256`, `sha512`, `sha3_256` | xavfsiz, keng tarqalgan |
| `blake2b`, `blake2s` | juda tez, kalit va "tuz" qoʻllab-quvvatlaydi |
| `shake_128`, `shake_256` | natija uzunligini oʻzingiz tanlaysiz |

## Boʻlaklab xeshlash: update
Katta faylni bir yoʻla xotiraga yuklamasdan, boʻlak-boʻlak xeshlash mumkin — natija bir xil:

```py
import hashlib

h = hashlib.sha256()
h.update(b"Salom, ")
h.update(b"dunyo")
print(h.hexdigest() == hashlib.sha256(b"Salom, dunyo").hexdigest())
```

## SHAKE va BLAKE2
```py
import hashlib

print(hashlib.shake_128(b"Mirae").hexdigest(8))      # 8 bayt = 16 hex belgi
print(hashlib.shake_256(b"Mirae").hexdigest(4))
print(hashlib.blake2b(b"Mirae", digest_size=10).hexdigest())
print(hashlib.blake2b(b"Mirae", key=b"maxfiy", digest_size=10).hexdigest())  # kalitli
```

## Parolni toʻgʻri saqlash
Parolni **hech qachon** ochiq saqlamang. Har bir foydalanuvchiga tasodifiy **tuz** (salt) beriladi va `tuz + parol` xeshlanadi — bir xil parollar ham har xil xeshga ega boʻladi:

```py
import hashlib
import hmac
import secrets


def xeshla(parol, tuz=None):
    tuz = tuz or secrets.token_hex(8)
    return tuz, hashlib.blake2b(parol.encode(), salt=bytes.fromhex(tuz)).hexdigest()


def tekshir(parol, tuz, xesh):
    return hmac.compare_digest(xeshla(parol, tuz)[1], xesh)


tuz, x = xeshla("qwerty123")
print(tekshir("qwerty123", tuz, x), tekshir("qwerty124", tuz, x))
```

> Haqiqiy loyihalarda tayyor yechimdan foydalaning: Django parollarni avtomatik `PBKDF2` bilan xeshlaydi. `hmac.compare_digest` esa vaqt boʻyicha hujumdan himoya qiladi.
''', [
    P('import hashlib\nprint(len(hashlib.sha256(b"a").hexdigest()), len(hashlib.sha256(b"a" * 1000).hexdigest()))', "1 1000", "32 32", "64 4000"),
    P('import hashlib\nprint(hashlib.md5(b"x").hexdigest() == hashlib.md5(b"x").hexdigest())', "False", "x", "Xato"),
    P('import hashlib\nprint(len(hashlib.shake_128(b"x").hexdigest(5)))', "5", "128", "16"),
    P('import hashlib\nprint(hashlib.sha256("salom").hexdigest())', "salom", "64", "None",
      why="Xesh-funksiyalar **bayt** qabul qiladi. Satrni avval `.encode()` qiling."),
    P('import hashlib\nh = hashlib.sha1()\nh.update(b"ab")\nh.update(b"c")\nprint(h.hexdigest() == hashlib.sha1(b"abc").hexdigest())', "False", "abc", "Xato"),
    P('import hashlib\nprint(hashlib.blake2b(b"x", digest_size=4).digest_size * 8)', "4", "512", "64"),
    P('import hashlib\na = hashlib.sha256(b"parol").hexdigest()\nb = hashlib.sha256(b"Parol").hexdigest()\nprint(sum(x == y for x, y in zip(a, b)) < 20)', "False", "Xato", "0", lv=2,
      why="Bitta harf farq qilsa ham xesh deyarli butunlay oʻzgaradi — mos keladigan belgilar tasodifiy darajada kam (64 tadan ~4)."),
    Q("Xeshlash va shifrlashning asosiy farqi?", "Xeshdan asl maʼlumotni qaytarib boʻlmaydi, shifrlangan matnni esa kalit bilan ochish mumkin", "Ular bir xil narsa", "Xesh har safar har xil chiqadi", "Shifrlash tezroq"),
    Q("Parol xeshlanganda nega \"tuz\" (salt) qoʻshiladi?", "Bir xil parollar har xil xeshga ega boʻlishi va tayyor xesh jadvallari ishlamasligi uchun", "Xeshni qisqartirish uchun", "Parolni keyin ochish uchun", "Tezlikni oshirish uchun"),
    F("SHA-256", "`sha256(matn)` — matnning UTF-8 baytlaridan SHA-256 dayjestini (hex satr) qaytarsin.",
      "import hashlib\n\n\ndef sha256(matn):\n    return hashlib.sha256(matn.encode('utf-8')).hexdigest()",
      'sha256("")', 'sha256("Mirae")', 'sha256("Oʻzbekiston")', lv=1),
    F("F.I.Sh. barmoq izi", "`fio(familiya, ism, otasi)` — uchalasini bitta boʻsh joy bilan ulab, SHA-256 dayjestining birinchi 16 belgisini qaytarsin (20-§, 1-topshiriq).",
      "import hashlib\n\n\ndef fio(familiya, ism, otasi):\n    return hashlib.sha256(f'{familiya} {ism} {otasi}'.encode()).hexdigest()[:16]",
      'fio("Karimova", "Madina", "Akmal qizi")', 'fio("Aripov", "Mirsaid", "Mirsidiqovich")', 'fio("", "", "")', lv=1),
    F("SHAKE uzunliklari", "`shake(matn, n)` — `(shake_128, shake_256)` dayjestlari, har biri `n` baytlik hex satr (20-§, 2-topshiriq).",
      "import hashlib\n\n\ndef shake(matn, n):\n    b = matn.encode()\n    return hashlib.shake_128(b).hexdigest(n), hashlib.shake_256(b).hexdigest(n)",
      'shake("Python", 4)', 'shake("", 2)', 'shake("abc", 8)'),
    F("Fayl nazorat summasi", "`fayl_md5(nom)` — faylni `\"rb\"` rejimida 4 baytlik boʻlaklab oʻqib (`update`), MD5 dayjestini qaytarsin (20-§, 3-topshiriq). `maqola.txt` tayyor.",
      "import hashlib\n\n\ndef fayl_md5(nom):\n    h = hashlib.md5()\n    with open(nom, 'rb') as f:\n        while bolak := f.read(4):\n            h.update(bolak)\n    return h.hexdigest()",
      'fayl_md5("maqola.txt")', 'fayl_md5("maqola.txt") == __import__("hashlib").md5(open("maqola.txt", "rb").read()).hexdigest()', 'fayl_md5("yoq.txt")', files=MATN_FAYL),
    F("Algoritmlarni solishtirish", "`uzunliklar(matn)` — `md5`, `sha1`, `sha256`, `sha512`, `blake2b` algoritmlari dayjestining **bitlardagi** uzunligi `{nom: bitlar}` (20-§, 5-topshiriq).",
      "import hashlib\n\n\ndef uzunliklar(matn):\n    return {n: hashlib.new(n, matn.encode()).digest_size * 8 for n in ['md5', 'sha1', 'sha256', 'sha512', 'blake2b']}",
      'uzunliklar("a")', 'uzunliklar("") == uzunliklar("uzun matn " * 100)', 'uzunliklar("x")["sha256"]', lv=1),
    F("Takroriy fayllar", "`takrorlar(fayllar)` — `{nom: matn}` lugʻatida mazmuni bir xil boʻlgan fayllar guruhlarini topsin (SHA-256 boʻyicha). Natija — har guruh nomlari alifbo boʻyicha saralangan roʻyxatlar roʻyxati, faqat 2+ fayllik guruhlar, guruhlar birinchi nom boʻyicha saralangan.",
      "import hashlib\n\n\ndef takrorlar(fayllar):\n    g = {}\n    for nom, m in fayllar.items():\n        g.setdefault(hashlib.sha256(m.encode()).hexdigest(), []).append(nom)\n    return sorted(sorted(v) for v in g.values() if len(v) > 1)",
      'takrorlar({"a.txt": "salom", "b.txt": "dunyo", "c.txt": "salom", "d.txt": "dunyo", "e.txt": "?"})', 'takrorlar({})', 'takrorlar({"x": "1", "y": "2"})', lv=2),
    F("Tuzli xesh", "`xeshla(parol, tuz)` — `blake2b(parol, salt=tuz baytlari)` dayjestini qaytarsin (tuz — 16 tagacha belgili satr, `.encode()`). `tekshir(parol, tuz, xesh)` — `hmac.compare_digest` bilan solishtirsin.",
      "import hashlib\nimport hmac\n\n\ndef xeshla(parol, tuz):\n    return hashlib.blake2b(parol.encode(), salt=tuz.encode()).hexdigest()\n\n\ndef tekshir(parol, tuz, xesh):\n    return hmac.compare_digest(xeshla(parol, tuz), xesh)",
      'xeshla("qwerty", "tuz1") != xeshla("qwerty", "tuz2")', 'tekshir("qwerty", "a1", xeshla("qwerty", "a1"))', 'tekshir("qwertY", "a1", xeshla("qwerty", "a1"))', 'len(xeshla("x", ""))', lv=2),
    F("Xabar imzosi", "`imzo(xabar, kalit)` — HMAC-SHA256 imzosining birinchi 16 belgisi. `haqiqiymi(xabar, kalit, i)` — imzo mos kelsa `True` (API'larda soʻrov soxta emasligini tekshirish shunday).",
      "import hashlib\nimport hmac\n\n\ndef imzo(xabar, kalit):\n    return hmac.new(kalit.encode(), xabar.encode(), hashlib.sha256).hexdigest()[:16]\n\n\ndef haqiqiymi(xabar, kalit, i):\n    return hmac.compare_digest(imzo(xabar, kalit), i)",
      'imzo("toʻlov=5000", "maxfiy")', 'haqiqiymi("toʻlov=5000", "maxfiy", imzo("toʻlov=5000", "maxfiy"))', 'haqiqiymi("toʻlov=9000", "maxfiy", imzo("toʻlov=5000", "maxfiy"))', lv=3),
    L("docs", "py-hashlib"),
    L("docs", "py-secrets"),
    L("lc", "encode-and-decode-tinyurl", note="Qisqa havola uchun xeshning bir qismidan foydalanib koʻring."),
])

# ---------------------------------------------------------------- 10.20
TOPIC("pickle-shelve", "Obyektlarni saqlash: pickle va shelve", "Seriallashtirish, fayllarga yozish va kitobdagi fayl masalalari", 25, r'''
Dastur tugashi bilan oʻzgaruvchilardagi barcha maʼlumot yoʻqoladi. Ularni faylga saqlab, keyin **aynan oʻsha koʻrinishda** qaytarib olish — **seriallashtirish** deyiladi.

| Usul | Nima saqlaydi | Kim oʻqiy oladi |
|---|---|---|
| `json` (10.6-mavzu) | lugʻat, roʻyxat, satr, son | istalgan dasturlash tili |
| `pickle` | deyarli istalgan Python obyekti | faqat Python |
| `shelve` | pickle + kalit boʻyicha lugʻat | faqat Python |

## pickle: dumps / loads
```py
import pickle

malumot = {"ism": "Madina", "baholar": (5, 4, 5), "faol": True, "toʻplam": {1, 2}}
b = pickle.dumps(malumot)              # obyekt → baytlar
print(type(b).__name__, len(b) > 0)
qayta = pickle.loads(b)                # baytlar → obyekt
print(qayta)
print(qayta == malumot, qayta is malumot)
```

> JSON `tuple` va `set` ni saqlay olmaydi — pickle esa ularni ham, oʻzingiz yozgan sinf obyektlarini ham aslicha saqlaydi.

## Faylga yozish va oʻqish
Pickle **ikkilik** format — fayl `"wb"` / `"rb"` rejimida ochiladi:

```py
import pickle


class Talaba:
    def __init__(self, ism, ball):
        self.ism, self.ball = ism, ball


guruh = [Talaba("Ali", 85), Talaba("Gulnoza", 97)]
with open("guruh.pkl", "wb") as f:
    pickle.dump(guruh, f)

with open("guruh.pkl", "rb") as f:
    yuklangan = pickle.load(f)
print([(t.ism, t.ball) for t in yuklangan])
```

!> **Hech qachon** ishonchsiz manbadan kelgan pickle faylni ochmang! `pickle.load` fayl ichidagi istalgan kodni bajarishi mumkin. Notanish maʼlumot uchun `json` ishlating.

## Kitobdagi "komponentali fayl" masalalari
Kitobning 21-§ topshiriqlari sonlar yozilgan faylni "komponentalar ketma-ketligi" deb qaraydi. Python'da bunday faylni roʻyxatni pickle qilib yasash qulay:

```py
import pickle

with open("f.pkl", "wb") as f:
    pickle.dump([4, -7, 12, 3, -1, 8], f)

with open("f.pkl", "rb") as f:
    sonlar = pickle.load(f)

juftlar = [x for x in sonlar if x % 2 == 0]
with open("g.pkl", "wb") as g:
    pickle.dump(juftlar, g)

manfiylar = [x for x in sonlar if x < 0]
print("juftlar:", juftlar)
print("oxirgi manfiy:", manfiylar[-1] if manfiylar else None)
```

## shelve — fayldagi lugʻat
`shelve` pickle ustiga qurilgan: fayl xuddi **lugʻatdek** ishlaydi, kalitlar — satrlar.

```py norun
import shelve

with shelve.open("kutubxona") as db:
    db["kitob1"] = {"nom": "Oʻtkan kunlar", "yil": 1926}
    db["kitob2"] = {"nom": "Kecha va kunduz", "yil": 1936}

with shelve.open("kutubxona") as db:
    for kalit in db:
        print(kalit, db[kalit]["nom"])
```

> `shelve` operatsion tizimdagi `dbm` modulidan foydalanadi — u bu ilova ichidagi Python'da yoʻq, shuning uchun misol namuna sifatida berilgan. Kompyuteringizda bemalol ishlaydi.
''', [
    P('import pickle\nprint(pickle.loads(pickle.dumps((1, "a"))))', "[1, 'a']", "b'(1, a)'", "Xato"),
    P('import pickle\nx = [1, 2]\ny = pickle.loads(pickle.dumps(x))\nprint(x == y, x is y)', "True True", "False False", "Xato"),
    P('import json\ntry:\n    json.dumps({1, 2})\nexcept TypeError:\n    print("json olmaydi")', "{1, 2}", "[1, 2]", "Xato chiqmaydi"),
    P('import pickle\nprint(type(pickle.dumps("salom")).__name__)', "str", "pickle", "list"),
    P('import pickle\nd = {"t": {3, 1}}\nprint(sorted(pickle.loads(pickle.dumps(d))["t"]))', "{1, 3}", "[3, 1]", "Xato"),
    P('import pickle\nwith open("x.pkl", "wb") as f:\n    pickle.dump([1, 2, 3], f)\nwith open("x.pkl", "rb") as f:\n    print(sum(pickle.load(f)))', "[1, 2, 3]", "123", "Xato"),
    P('import pickle\ntry:\n    pickle.dumps(lambda x: x)\nexcept Exception as e:\n    print(type(e).__name__)', "TypeError", "None", "Hech narsa", lv=2,
      why="Lambda va ichki funksiyalarni pickle qilib boʻlmaydi — ular nom orqali topiladi, lambda esa nomsiz."),
    Q("Notanish odam yuborgan `.pkl` faylni `pickle.load` bilan ochish nega xavfli?", "Pickle fayl ichidagi ixtiyoriy kodni bajarishi mumkin", "Fayl juda katta boʻladi", "Maʼlumot buziladi", "Hech qanday xavf yoʻq"),
    Q("Pickle faylni qaysi rejimda ochish kerak?", "Yozish uchun `\"wb\"`, oʻqish uchun `\"rb\"` (ikkilik)", "`\"w\"` va `\"r\"`", "`\"a\"`", "`\"x\"`"),
    F("Saqlash va yuklash", "`saqla(nom, obyekt)` — obyektni `nom` fayliga pickle qilib yozsin; `yukla(nom)` — fayldan qaytarib olsin (yoʻq boʻlsa `FileNotFoundError`).",
      "import pickle\n\n\ndef saqla(nom, obyekt):\n    with open(nom, 'wb') as f:\n        pickle.dump(obyekt, f)\n\n\ndef yukla(nom):\n    with open(nom, 'rb') as f:\n        return pickle.load(f)",
      '(saqla("d.pkl", {"a": (1, 2), "b": {3}}), yukla("d.pkl"))[-1]', '(saqla("s.pkl", "salom"), yukla("s.pkl"))[-1]', 'yukla("yoq.pkl")', lv=1),
    F("Nusxa koʻchirish", "`nusxa(f1, f2)` — `f1` dagi pickle qilingan roʻyxatni tartibini saqlagan holda `f2` ga koʻchirsin va `f2` dagi roʻyxatni qaytarsin (21-§, 1-topshiriq). Sinov fayllarini `tayyorla.yoz(nom, obyekt)` yaratadi.",
      "import pickle\n\n\ndef nusxa(f1, f2):\n    with open(f1, 'rb') as a:\n        r = pickle.load(a)\n    with open(f2, 'wb') as b:\n        pickle.dump(r, b)\n    with open(f2, 'rb') as b:\n        return pickle.load(b)",
      '(__import__("tayyorla").yoz("f1.pkl", [3, 1, 2]), nusxa("f1.pkl", "f2.pkl"))[-1]', '(__import__("tayyorla").yoz("a.pkl", []), nusxa("a.pkl", "b.pkl"))[-1]', '(__import__("tayyorla").yoz("c.pkl", ["x", 5.5]), nusxa("c.pkl", "c2.pkl"))[-1]', files=TAYYORLA_PKL),
    F("Ikki raqam", "`ikki_raqam(f)` — `f` faylida belgilar roʻyxati. Dastlabki ikki komponenta raqam boʻlsa, ularning yigʻindisini, aks holda `None` qaytarsin (21-§, 2-topshiriq).",
      "import pickle\n\n\ndef ikki_raqam(f):\n    with open(f, 'rb') as fh:\n        b = pickle.load(fh)\n    if len(b) >= 2 and b[0].isdigit() and b[1].isdigit():\n        return int(b[0]) + int(b[1])\n    return None",
      '(__import__("tayyorla").yoz("f.pkl", ["7", "5", "a"]), ikki_raqam("f.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", ["7", "x"]), ikki_raqam("f.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", ["0", "0"]), ikki_raqam("f.pkl"))[-1]', files=TAYYORLA_PKL),
    F("Juftlarni koʻchirish", "`juftlar(f, g)` — `f` dagi butun sonlardan juftlarini `g` fayliga yozsin va ularni qaytarsin (21-§, 3-topshiriq).",
      "import pickle\n\n\ndef juftlar(f, g):\n    with open(f, 'rb') as a:\n        r = [x for x in pickle.load(a) if x % 2 == 0]\n    with open(g, 'wb') as b:\n        pickle.dump(r, b)\n    return r",
      '(__import__("tayyorla").yoz("f.pkl", [4, -7, 12, 3, -1, 8]), juftlar("f.pkl", "g.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", [1, 3]), juftlar("f.pkl", "g.pkl"))[-1]',
      '(__import__("tayyorla").yoz("f.pkl", [2, 0, -2]), juftlar("f.pkl", "g.pkl"), open("g.pkl", "rb").read() == __import__("pickle").dumps([2, 0, -2]))[-1]', files=TAYYORLA_PKL),
    F("Toq oʻrinlar", "`toq_orin(f)` — `f` dagi haqiqiy sonlardan **toq nomerli** oʻrinlarda (1-, 3-, 5-, ... — 1 dan sanaganda) turganlarining modul boʻyicha eng kattasini qaytarsin (21-§, 4-topshiriq). Boʻsh boʻlsa `None`.",
      "import pickle\n\n\ndef toq_orin(f):\n    with open(f, 'rb') as a:\n        r = pickle.load(a)[::2]\n    return max(r, key=abs) if r else None",
      '(__import__("tayyorla").yoz("f.pkl", [1.5, 100, -7.25, 9, 3]), toq_orin("f.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", []), toq_orin("f.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", [2.0]), toq_orin("f.pkl"))[-1]', files=TAYYORLA_PKL),
    F("Oxirgi manfiy", "`oxirgi_manfiy(f)` — `f` faylidagi sonlarning oxirgi manfiysini qaytarsin, yoʻq boʻlsa `None` (21-§, 5-topshiriq).",
      "import pickle\n\n\ndef oxirgi_manfiy(f):\n    with open(f, 'rb') as a:\n        r = pickle.load(a)\n    for x in reversed(r):\n        if x < 0:\n            return x\n    return None",
      '(__import__("tayyorla").yoz("f.pkl", [4, -7, 12, 3, -1, 8]), oxirgi_manfiy("f.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", [1, 2]), oxirgi_manfiy("f.pkl"))[-1]', '(__import__("tayyorla").yoz("f.pkl", [-0.5]), oxirgi_manfiy("f.pkl"))[-1]', lv=1, files=TAYYORLA_PKL),
    F("Doimiy hisoblagich", "`tashrif(nom)` — fayl mavjud boʻlsa undagi sonni, aks holda 0 ni olib, 1 ga oshirsin, faylga qayta saqlasin va yangi qiymatni qaytarsin (dastur har ochilganda tashriflarni sanash).",
      "import os\nimport pickle\n\n\ndef tashrif(nom):\n    n = 0\n    if os.path.exists(nom):\n        with open(nom, 'rb') as f:\n            n = pickle.load(f)\n    n += 1\n    with open(nom, 'wb') as f:\n        pickle.dump(n, f)\n    return n",
      '(tashrif("t.pkl"), tashrif("t.pkl"), tashrif("t.pkl"))[-1]', 'tashrif("yangi.pkl")', '(tashrif("a.pkl"), tashrif("b.pkl"), tashrif("a.pkl"))', lv=2),
    F("Kontaktlar daftari", "`Kontakt(ism, tel)` sinfi; `saqla(nom, kontaktlar)` — obyektlar roʻyxatini pickle faylga yozsin; `topish(nom, qism)` — fayldan yuklab, ismida `qism` (katta-kichik farqsiz) uchragan kontaktlarning `\"ism: tel\"` satrlarini qaytarsin.",
      "import pickle\n\n\nclass Kontakt:\n    def __init__(self, ism, tel):\n        self.ism, self.tel = ism, tel\n\n\ndef saqla(nom, kontaktlar):\n    with open(nom, 'wb') as f:\n        pickle.dump(kontaktlar, f)\n\n\ndef topish(nom, qism):\n    with open(nom, 'rb') as f:\n        r = pickle.load(f)\n    return [f'{k.ism}: {k.tel}' for k in r if qism.lower() in k.ism.lower()]",
      '(saqla("k.pkl", [Kontakt("Ali Valiyev", "+998901112233"), Kontakt("Malika", "+998935554433"), Kontakt("Alisher", "+998977778899")]), topish("k.pkl", "ali"))[-1]',
      '(saqla("k.pkl", []), topish("k.pkl", "a"))[-1]', '(saqla("k.pkl", [Kontakt("Bek", "1")]), topish("k.pkl", ""))[-1]', lv=3),
    L("docs", "py-pickle"),
    L("docs", "py-shelve"),
    L("lc", "encode-and-decode-strings", note="Oʻz seriallashtirish formatingizni yozing: roʻyxat → satr → roʻyxat."),
])
