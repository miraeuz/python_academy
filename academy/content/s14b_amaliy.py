from dsl import TOPIC, P, Q, F, PR, L

# Section 14 (continued) — workshop topics 14.8–14.13, from the book's §9–§11, §14, §17–§19 tasks.


def _tublar(n):
    return [x for x in range(2, n + 1) if all(x % d for d in range(2, int(x ** 0.5) + 1))]


FAYLLAR = {
    "tub_son.txt": "\n".join(map(str, _tublar(1000))) + "\n",
    "ruyhat.txt": "Karimov\nAbdullayev\nToshmatova\nRahimov\nKarimov\nYusupova\nAliyev\nAbdullayev\nNazarov\nQodirova\n",
    "baholar.csv": "ism,matematika,fizika,informatika\nAli,5,4,5\nMadina,5,5,5\nBekzod,3,4,4\n",
    "papka/a.txt": "salom\n",
    "papka/b.txt": "Python dasturlash tili\n",
    "papka/ichki/c.txt": "",
}

LUGAT = {"lugat.py": '''LUGAT = {
    "olma": "apple",
    "kitob": "book",
    "qalam": "pen",
    "inson": "human",
    "suv": "water",
    "quyosh": "sun",
    "maktab": "school",
    "doʻst": "friend",
    "uy": "house",
    "daraxt": "tree",
}
'''}

BAZA = {"baza.py": '''import sqlite3


def yarat():
    """Mashqlar uchun xotirada yangi baza: oquvchi, dokon, apteka va ombor jadvallari."""
    db = sqlite3.connect(":memory:")
    db.executescript("""
    CREATE TABLE oquvchi (id INTEGER PRIMARY KEY, familiya TEXT, ism TEXT, sinf INTEGER, guruh TEXT, tugilgan TEXT);
    INSERT INTO oquvchi (familiya, ism, sinf, guruh, tugilgan) VALUES
        ('Karimova', 'Madina', 9, 'A', '2011-03-15'),
        ('Aliyev', 'Bekzod', 9, 'B', '2010-11-02'),
        ('Rahimov', 'Sardor', 10, 'A', '2009-07-21'),
        ('Yusupova', 'Nilufar', 11, 'A', '2008-12-30'),
        ('Nazarov', 'Jasur', 10, 'B', '2010-01-09');

    CREATE TABLE dokon (id INTEGER PRIMARY KEY, nom TEXT, birlik TEXT, narx REAL, miqdor REAL);
    INSERT INTO dokon (nom, birlik, narx, miqdor) VALUES
        ('Non', 'dona', 4000, 50), ('Sut', 'litr', 12000, 20), ('Guruch', 'kg', 18000, 35.5),
        ('Shakar', 'kg', 14000, 10), ('Choy', 'quti', 25000, 8);

    CREATE TABLE apteka (id INTEGER PRIMARY KEY, dori TEXT, birlik TEXT, narx REAL, miqdor INTEGER);
    INSERT INTO apteka (dori, birlik, narx, miqdor) VALUES
        ('Paratsetamol', 'quti', 8500, 40), ('Ibuprofen', 'quti', 15000, 12),
        ('Vitamin C', 'shisha', 22000, 25), ('Yod', 'shisha', 6000, 0);

    CREATE TABLE ombor (id INTEGER PRIMARY KEY, inventar TEXT, birlik TEXT, narx REAL, miqdor INTEGER, masul TEXT);
    INSERT INTO ombor (inventar, birlik, narx, miqdor, masul) VALUES
        ('Stol', 'dona', 450000, 12, 'Toshmatov A.'), ('Stul', 'dona', 180000, 40, 'Toshmatov A.'),
        ('Proyektor', 'dona', 3200000, 2, 'Qodirova M.'), ('Doska', 'dona', 900000, 5, 'Rahimov S.');
    """)
    return db
'''}

# ---------------------------------------------------------------- 14.8
TOPIC("am-fayllar", "Fayl masalalari", "Matnli va CSV fayllar bilan amaliy masalalar (kitob: 9-§, 21-§)", 35, r'''
## Eslatma
```py norun
with open("fayl.txt", encoding="utf-8") as f:        # oʻqish
    qatorlar = f.read().splitlines()

with open("fayl.txt", "w", encoding="utf-8") as f:   # qayta yozish (eski mazmun oʻchadi!)
    f.write("yangi\n")

with open("fayl.txt", "a", encoding="utf-8") as f:   # oxiriga qoʻshish
    f.write("yana bir qator\n")
```

| Rejim | Maʼnosi |
|---|---|
| `"r"` | oʻqish (standart) |
| `"w"` | yozish — fayl tozalanadi |
| `"a"` | oxiriga qoʻshish |
| `"x"` | faqat yangi fayl yaratish |

## Yechilgan masala: har yuzlikdagi tub sonlar (kitob, 9-§, 1-topshiriq)
Avval faylni yasaymiz (kitobda `Tub_son.txt` tayyor deb olinadi), keyin oʻqib hisoblaymiz:

```py
def tubmi(x):
    return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))


with open("tub_son.txt", "w") as f:
    for x in range(2, 1001):
        if tubmi(x):
            f.write(f"{x}\n")

with open("tub_son.txt") as f:
    sonlar = [int(q) for q in f]

yuzliklar = [0] * 10
for x in sonlar:
    yuzliklar[(x - 1) // 100] += 1
for i, n in enumerate(yuzliklar):
    print(f"{i * 100 + 1:>4}–{(i + 1) * 100:<4} {n:>3} ta", "█" * (n // 2))
```

## Yechilgan masala: familiyalar roʻyxati (9-§, 2–5-topshiriqlar)
```py
with open("ruyhat.txt", "w", encoding="utf-8") as f:
    f.write("Karimov\nAbdullayev\nRahimov\nKarimov\nAliyev\n")

with open("ruyhat.txt", encoding="utf-8") as f:
    fam = [q.strip() for q in f if q.strip()]

print("Abdullayev" in fam)                              # bormi?
print(sorted({x for x in fam if fam.count(x) > 1}))     # takrorlanganlar
print(len(set(fam)))                                     # nechta xil
print(sorted(fam))                                       # alifbo tartibida
```

> `ruyhat.txt`, `tub_son.txt`, `baholar.csv` va `papka/` mashqlarda **tayyor** turadi — ularni 🔒 tablarda koʻrishingiz mumkin.
''', [
    P('with open("t.txt", "w") as f:\n    f.write("bir\\nikki\\n")\nwith open("t.txt") as f:\n    print(f.readlines())', "['bir', 'ikki']", "bir\nikki", "2"),
    P('with open("t.txt", "w") as f:\n    print(f.write("salom"))', "None", "salom", "True"),
    P('with open("t.txt", "w") as f:\n    f.write("A")\nwith open("t.txt", "w") as f:\n    f.write("B")\nwith open("t.txt", "a") as f:\n    f.write("C")\nprint(open("t.txt").read())', "ABC", "AC", "C"),
    Q("Faylni `\"w\"` rejimida ochganda unda avval yozilgan maʼlumot bilan nima boʻladi?", "Oʻchib ketadi — fayl boʻsh holda ochiladi", "Saqlanib qoladi, yangi maʼlumot oxiriga qoʻshiladi", "Xato chiqadi", "Fayl faqat oʻqish uchun ochiladi"),
    F("Yuzliklar", "`yuzliklar(nom)` — `nom` faylidagi (har qatorda bitta) 1..1000 oraligʻidagi sonlarning har bir yuzlikka (1–100, 101–200, ...) nechtadan toʻgʻri kelishini 10 ta sondan iborat roʻyxat qilib qaytarsin (9-§, 1-topshiriq).",
      "def yuzliklar(nom):\n    r = [0] * 10\n    with open(nom) as f:\n        for q in f:\n            if q.strip():\n                r[(int(q) - 1) // 100] += 1\n    return r",
      'yuzliklar("tub_son.txt")', 'sum(yuzliklar("tub_son.txt"))', 'yuzliklar("tub_son.txt")[9]', lv=1, files=FAYLLAR),
    F("Familiya bormi?", "`bormi(nom, familiya)` — faylda shu familiya (katta-kichik farqsiz) bormi? (9-§, 2-topshiriq).",
      "def bormi(nom, familiya):\n    with open(nom, encoding='utf-8') as f:\n        return familiya.lower() in (q.strip().lower() for q in f)",
      'bormi("ruyhat.txt", "Abdullayev")', 'bormi("ruyhat.txt", "abdullayev")', 'bormi("ruyhat.txt", "Sobirov")', lv=1, files=FAYLLAR),
    F("Takrorlanganlar", "`takrorlar(nom)` — faylda bir necha marta uchragan familiyalar (alifbo tartibida, har biri bir marta) (9-§, 3-topshiriq).",
      "def takrorlar(nom):\n    with open(nom, encoding='utf-8') as f:\n        fam = [q.strip() for q in f if q.strip()]\n    return sorted({x for x in fam if fam.count(x) > 1})",
      'takrorlar("ruyhat.txt")', '(open("b.txt", "w").write("A\\nB\\n"), takrorlar("b.txt"))[-1]', '(open("c.txt", "w").write(""), takrorlar("c.txt"))[-1]', lv=1, files=FAYLLAR),
    F("Nechta xil", "`nechta_xil(nom)` — faylda necha xil familiya yozilgan (boʻsh qatorlar hisoblanmaydi) (9-§, 4-topshiriq).",
      "def nechta_xil(nom):\n    with open(nom, encoding='utf-8') as f:\n        return len({q.strip() for q in f if q.strip()})",
      'nechta_xil("ruyhat.txt")', '(open("x.txt", "w").write("A\\n\\nA\\n"), nechta_xil("x.txt"))[-1]', '(open("y.txt", "w").write(""), nechta_xil("y.txt"))[-1]', lv=1, files=FAYLLAR),
    F("Alifbo tartibida", "`tartibla(nom, yangi)` — familiyalarni alifbo tartibida `yangi` fayliga (har qatorda bittadan) yozsin va `yangi` dagi familiyalar roʻyxatini qaytarsin (9-§, 5-topshiriq).",
      "def tartibla(nom, yangi):\n    with open(nom, encoding='utf-8') as f:\n        fam = sorted(q.strip() for q in f if q.strip())\n    with open(yangi, 'w', encoding='utf-8') as f:\n        f.write('\\n'.join(fam) + '\\n')\n    with open(yangi, encoding='utf-8') as f:\n        return f.read().split()",
      'tartibla("ruyhat.txt", "saralangan.txt")', 'tartibla("ruyhat.txt", "s.txt")[0]', 'len(tartibla("ruyhat.txt", "s.txt"))', files=FAYLLAR),
    F("wc", "`wc(nom)` — fayldagi `(qatorlar, soʻzlar, belgilar)` soni (Unix'dagi `wc` buyrugʻi kabi).",
      "def wc(nom):\n    with open(nom, encoding='utf-8') as f:\n        m = f.read()\n    return len(m.splitlines()), len(m.split()), len(m)",
      'wc("ruyhat.txt")', 'wc("papka/b.txt")', 'wc("papka/ichki/c.txt")', lv=1, files=FAYLLAR),
    F("Qoʻshish", "`qosh(nom, familiya)` — familiyani faylning oxiriga yangi qator qilib qoʻshsin (`\"a\"` rejimi) va fayldagi qatorlar sonini qaytarsin.",
      "def qosh(nom, familiya):\n    with open(nom, 'a', encoding='utf-8') as f:\n        f.write(familiya + '\\n')\n    with open(nom, encoding='utf-8') as f:\n        return len(f.read().splitlines())",
      'qosh("ruyhat.txt", "Sobirov")', '(qosh("yangi.txt", "A"), qosh("yangi.txt", "B"))', 'qosh("ruyhat.txt", "X")', lv=1, files=FAYLLAR),
    F("Almashtirish", "`almashtir(nom, eski, yangi)` — fayldagi barcha `eski` soʻzlarini `yangi` ga almashtirib, faylni qayta yozsin va nechta almashtirish boʻlganini qaytarsin.",
      "def almashtir(nom, eski, yangi):\n    with open(nom, encoding='utf-8') as f:\n        m = f.read()\n    n = m.count(eski)\n    with open(nom, 'w', encoding='utf-8') as f:\n        f.write(m.replace(eski, yangi))\n    return n",
      '(almashtir("ruyhat.txt", "Karimov", "Karimova"), open("ruyhat.txt", encoding="utf-8").read().count("Karimova"))', 'almashtir("ruyhat.txt", "Zzz", "A")', 'almashtir("papka/b.txt", "a", "A")', lv=2, files=FAYLLAR),
    F("Bosh qatorlarni tozalash", "`tozala(nom)` — fayldagi boʻsh (yoki faqat boʻsh joydan iborat) qatorlarni oʻchirib, faylni qayta yozsin va nechta qator oʻchganini qaytarsin.",
      "def tozala(nom):\n    with open(nom, encoding='utf-8') as f:\n        q = f.read().splitlines()\n    toza = [x for x in q if x.strip()]\n    with open(nom, 'w', encoding='utf-8') as f:\n        f.write(''.join(x + '\\n' for x in toza))\n    return len(q) - len(toza)",
      '(open("t.txt", "w").write("a\\n\\n  \\nb\\n\\n"), tozala("t.txt"), open("t.txt").read())[1:]', 'tozala("ruyhat.txt")', '(open("e.txt", "w").write(""), tozala("e.txt"))[-1]', lv=2, files=FAYLLAR),
    F("CSV oʻrtacha", "`ortacha(nom)` — CSV faylda birinchi ustun ism, qolganlari baholar. `{ism: oʻrtacha (2 xona)}` qaytarsin (`csv` moduli bilan; kitob, 21.3).",
      "import csv\n\n\ndef ortacha(nom):\n    with open(nom, encoding='utf-8', newline='') as f:\n        r = csv.reader(f)\n        next(r)\n        return {q[0]: round(sum(map(int, q[1:])) / len(q[1:]), 2) for q in r}",
      'ortacha("baholar.csv")', 'max(ortacha("baholar.csv").items(), key=lambda kv: kv[1])[0]', '(open("b2.csv", "w").write("ism,a\\nX,3\\n"), ortacha("b2.csv"))[-1]', lv=2, files=FAYLLAR),
    F("CSV yozish", "`csv_yoz(nom, sarlavha, qatorlar)` — sarlavha va qatorlarni CSV faylga yozsin (`csv.writer`), soʻng faylni `csv.DictReader` bilan oʻqib lugʻatlar roʻyxatini qaytarsin.",
      "import csv\n\n\ndef csv_yoz(nom, sarlavha, qatorlar):\n    with open(nom, 'w', encoding='utf-8', newline='') as f:\n        w = csv.writer(f)\n        w.writerow(sarlavha)\n        w.writerows(qatorlar)\n    with open(nom, encoding='utf-8', newline='') as f:\n        return [dict(r) for r in csv.DictReader(f)]",
      'csv_yoz("t.csv", ["tovar", "narx"], [["Non", 4000], ["Sut, 1 l", 12000]])', 'csv_yoz("b.csv", ["a"], [])', 'csv_yoz("q.csv", ["izoh"], [[\'U "zoʻr" dedi\']])', lv=2),
    F("Papka hisoboti", "`hisobot(papka)` — papkadagi (ichki papkalar bilan) barcha fayllarning nisbiy yoʻli (`/` bilan) va hajmi (baytda) lugʻati, yoʻllar alifbo tartibida (`os.walk` bilan).",
      "import os\n\n\ndef hisobot(papka):\n    r = {}\n    for ildiz, _, fayllar in os.walk(papka):\n        for f in fayllar:\n            p = os.path.join(ildiz, f)\n            r[os.path.relpath(p, papka).replace(os.sep, '/')] = os.path.getsize(p)\n    return dict(sorted(r.items()))",
      'hisobot("papka")', 'sum(hisobot("papka").values())', 'hisobot("papka/ichki")', lv=3, files=FAYLLAR),
    F("Nusxa", "`nusxa(f1, f2)` — `f1` matnli fayl mazmunini qatorlar tartibini saqlagan holda `f2` ga koʻchirsin va koʻchirilgan qatorlar sonini qaytarsin (21-§, 1-topshiriq).",
      "def nusxa(f1, f2):\n    with open(f1, encoding='utf-8') as a, open(f2, 'w', encoding='utf-8') as b:\n        n = 0\n        for q in a:\n            b.write(q)\n            n += 1\n    return n",
      'nusxa("ruyhat.txt", "nusxa.txt")', '(nusxa("ruyhat.txt", "n.txt"), open("n.txt", encoding="utf-8").read() == open("ruyhat.txt", encoding="utf-8").read())', 'nusxa("papka/ichki/c.txt", "bosh.txt")', lv=1, files=FAYLLAR),
    PR("Familiyani qidirish", "Kirishda familiya. `ruyhat.txt` da u necha marta uchrasa — `N marta` chiqaring; uchramasa — `topilmadi`.",
      "fam = input().strip()\nwith open('ruyhat.txt', encoding='utf-8') as f:\n    n = sum(1 for q in f if q.strip() == fam)\nprint(f'{n} marta' if n else 'topilmadi')",
      "Karimov", "Aliyev", "Sobirov", lv=1, files=FAYLLAR),
    L("docs", "py-inputoutput"),
    L("exercism", "grep"),
])

# ---------------------------------------------------------------- 14.9
TOPIC("am-toplam-lugat", "Toʻplam va lugʻat masalalari", "set va dict bilan amaliy masalalar: tarjimon lugʻat (kitob: 10–11-§)", 30, r'''
## Toʻplamlar — eslatma
| Amal | Belgisi | Metod |
|---|---|---|
| birlashma | `a \| b` | `a.union(b)` |
| kesishma | `a & b` | `a.intersection(b)` |
| ayirma | `a - b` | `a.difference(b)` |
| simmetrik ayirma | `a ^ b` | `a.symmetric_difference(b)` |
| qism toʻplammi | `a <= b` | `a.issubset(b)` |

```py
a, b = set("informatika"), set("matematika")
print(sorted(a & b))           # ikkalasida ham bor harflar
print(sorted(a - b))           # faqat birinchisida
print(len(a | b))              # jami har xil harflar
```

## Kitobdagi masala: A ning B ga kirmagan belgilarini oʻchirish (10-§, 3-topshiriq)
Matndagi **tartibni** saqlash uchun toʻplamdan faqat tekshiruvda foydalanamiz:

```py
A, B = "dasturlash", "python"
b = set(B)
print("".join(ch for ch in A if ch in b))       # B da borlari qoladi
print("".join(ch for ch in A if ch not in b))   # B da borlari oʻchadi
```

## Lugʻatlar — tarjimon (kitob, 11-§ topshiriqlari)
```py
lugat = {"olma": "apple", "kitob": "book", "qalam": "pen", "inson": "human"}

print(lugat.get("inson", "topilmadi"))           # tarjima
lugat.setdefault("suv", "water")                 # yoʻq boʻlsa qoʻshadi
lugat.pop("qalam", None)                         # bor boʻlsa oʻchiradi
oxirgi = list(lugat)[-1]
print(oxirgi, "→", lugat[oxirgi])
print({v: k for k, v in lugat.items()})          # teskari lugʻat
```

> Mashqlarda `lugat.py` faylida 10 soʻzli `LUGAT` tayyor turadi. Funksiyalaringiz berilgan lugʻatni **oʻzgartirmasdan**, yangi lugʻat qaytarsin — bu yaxshi odat: kutilmagan "yon taʼsir" boʻlmaydi.

!> Lugʻat aylanayotganda (`for k in d:`) undan element oʻchirish yoki qoʻshish — `RuntimeError`. Avval `list(d)` nusxasini oling.
''', [
    P('a = {1, 2, 3}\nb = {2, 3, 4}\nprint(a ^ b)', "{2, 3}", "{1, 2, 3, 4}", "{1}"),
    P('d = {"a": 1}\nd.setdefault("a", 5)\nd.setdefault("b", 7)\nprint(d)', "{'a': 5, 'b': 7}", "{'a': 1}", "Xato"),
    P('print(len(set("Mississippi")))', "11", "3", "5"),
    Q("Lugʻatda yoʻq kalit uchun `d[\"x\"]` va `d.get(\"x\")` nima qaytaradi?", "`d[\"x\"]` — `KeyError`, `d.get(\"x\")` — `None`", "Ikkalasi ham `None`", "Ikkalasi ham `KeyError`", "`d[\"x\"]` — `None`, `d.get` — `KeyError`"),
    F("Harflar toʻplami", "`harflar(a)` — matnga kirgan **harflar** toʻplami nechta elementdan iborat (katta-kichik farqsiz, harf boʻlmaganlar hisobga olinmaydi) (10-§, 1-topshiriq).",
      "def harflar(a):\n    return len({ch.lower() for ch in a if ch.isalpha()})",
      'harflar("Salom, Dunyo!")', 'harflar("123 !?")', 'harflar("AaAa")', lv=1),
    F("Birlashma", "`birlashma(a, b)` — ikki matn harflari toʻplamlarining birlashmasi: `(elementlar soni, \"a\" bormi)` (10-§, 2-topshiriq).",
      "def birlashma(a, b):\n    u = set(a) | set(b)\n    return len(u), 'a' in u",
      'birlashma("kitob", "daftar")', 'birlashma("", "")', 'birlashma("xyz", "uvw")', lv=1),
    F("Faqat umumiylar", "`qoldir(a, b)` — `a` matnidan `b` ga kirmagan belgilarni oʻchiring (tartib saqlansin) (10-§, 3-topshiriq).",
      "def qoldir(a, b):\n    s = set(b)\n    return ''.join(ch for ch in a if ch in s)",
      'qoldir("dasturlash", "python")', 'qoldir("abc", "")', 'qoldir("salom dunyo", "aou ")', lv=1),
    F("Umumiylarni oʻchirish", "`ochir(a, b)` — `a` matnidan `b` ga kirgan belgilarni oʻchiring (tartib saqlansin) (10-§, 4-topshiriq).",
      "def ochir(a, b):\n    s = set(b)\n    return ''.join(ch for ch in a if ch not in s)",
      'ochir("dasturlash", "python")', 'ochir("abc", "")', 'ochir("Salom, dunyo!", " ,!")', lv=1),
    F("3 ni almashtirish", "`almash3(t)` — `t` toʻplamida `\"3\"` boʻlsa uni oʻchirsin, aks holda qoʻshsin; asl toʻplam oʻzgarmasin. Natija — saralangan roʻyxat (10-§, 5-topshiriq).",
      "def almash3(t):\n    return sorted(t ^ {'3'})",
      'almash3({"1", "3", "5"})', 'almash3({"1", "5"})', 'almash3(set())', '(t := {"3"}, almash3(t), t)[-1]', lv=1),
    F("Toʻplam tahlili", "`tahlil(a, b)` — ikki roʻyxat uchun `{\"umumiy\": ..., \"hammasi\": ..., \"faqat_a\": ..., \"faqat_b\": ...}` lugʻati (har biri saralangan roʻyxat).",
      "def tahlil(a, b):\n    a, b = set(a), set(b)\n    return {'umumiy': sorted(a & b), 'hammasi': sorted(a | b), 'faqat_a': sorted(a - b), 'faqat_b': sorted(b - a)}",
      "tahlil([1, 2, 3, 3], [2, 3, 4])", "tahlil([], [1])", 'tahlil(["olma", "nok"], ["nok", "uzum"])', lv=1),
    F("Agar yoʻq boʻlsa qoʻsh", "`qosh(l, soz, tarjima)` — `l` lugʻatida `soz` boʻlmasa qoʻshilgan **yangi** lugʻatni qaytarsin (bor boʻlsa oʻzgarishsiz nusxa) (11-§, 1 va 3-topshiriqlar).",
      "def qosh(l, soz, tarjima):\n    r = dict(l)\n    r.setdefault(soz, tarjima)\n    return r",
      '(L := __import__("lugat").LUGAT, len(qosh(L, "gul", "flower")), len(L))[1:]', 'qosh(__import__("lugat").LUGAT, "kitob", "BOOK")["kitob"]', 'qosh({}, "a", "b")', lv=1, files=LUGAT),
    F("Tarjima", "`tarjima(l, soz)` — soʻz tarjimasi (katta-kichik farqsiz, boʻsh joylarsiz); topilmasa `\"topilmadi\"` (11-§, 2-topshiriq).",
      "def tarjima(l, soz):\n    return l.get(soz.strip().lower(), 'topilmadi')",
      'tarjima(__import__("lugat").LUGAT, "inson")', 'tarjima(__import__("lugat").LUGAT, "  Maktab ")', 'tarjima(__import__("lugat").LUGAT, "mushuk")', lv=1, files=LUGAT),
    F("Soʻzni oʻchirish", "`ochir_soz(l, soz)` — `soz` (katta-kichik farqsiz, masalan `\"Qalam\"`) ni oʻchirilgan yangi lugʻat qaytarsin; boʻlmasa — nusxa (11-§, 4-topshiriq).",
      "def ochir_soz(l, soz):\n    r = dict(l)\n    r.pop(soz.lower(), None)\n    return r",
      '"qalam" in ochir_soz(__import__("lugat").LUGAT, "Qalam")', 'len(ochir_soz(__import__("lugat").LUGAT, "yoq"))', 'ochir_soz({"a": 1}, "A")', lv=1, files=LUGAT),
    F("Chetdagi soʻzni almashtirish", "`almashtir(l, qaysi, soz, tarjima)` — `qaysi` `\"birinchi\"` yoki `\"oxirgi\"`: shu oʻrindagi juftlikni yangi `soz: tarjima` bilan almashtirib, **tartibni saqlagan** yangi lugʻat qaytarsin (11-§, 5–6-topshiriqlar).",
      "def almashtir(l, qaysi, soz, tarjima):\n    j = list(l.items())\n    i = 0 if qaysi == 'birinchi' else len(j) - 1\n    j[i] = (soz, tarjima)\n    return dict(j)",
      'list(almashtir(__import__("lugat").LUGAT, "oxirgi", "gul", "flower").items())[-1]', 'list(almashtir(__import__("lugat").LUGAT, "birinchi", "nok", "pear"))[:2]', 'almashtir({"a": 1, "b": 2}, "oxirgi", "c", 3)', lv=2, files=LUGAT),
    F("Teskari lugʻat", "`teskari(l)` — inglizcha → oʻzbekcha lugʻat (qiymatlar takrorlansa, oxirgi kalit qoladi).",
      "def teskari(l):\n    return {v: k for k, v in l.items()}",
      'teskari(__import__("lugat").LUGAT)["water"]', 'teskari({"a": 1, "b": 1})', 'len(teskari(__import__("lugat").LUGAT))', lv=1, files=LUGAT),
    F("Harflar boʻyicha", "`harf_boyicha(l)` — soʻzlarni birinchi harfi boʻyicha guruhlang: `{harf: [soʻzlar alifbo tartibida]}`, harflar ham tartibda.",
      "def harf_boyicha(l):\n    r = {}\n    for s in sorted(l):\n        r.setdefault(s[0], []).append(s)\n    return r",
      'harf_boyicha(__import__("lugat").LUGAT)', 'harf_boyicha({})', 'harf_boyicha({"ari": 1, "anor": 2})', lv=2, files=LUGAT),
    F("Ikkita soʻz qoʻshish", "`qosh_kop(l, juftlar)` — `[(soʻz, tarjima), ...]` juftliklarini qoʻshgan yangi lugʻat qaytarsin; lugʻatda bor soʻzlar **oʻzgarmasin** va qoʻshilmagan soʻzlar roʻyxati ham qaytsin: `(yangi_lugʻat, oʻtkazib yuborilganlar)` (11-§, 3-topshiriq).",
      "def qosh_kop(l, juftlar):\n    r, otdi = dict(l), []\n    for s, t in juftlar:\n        if s in r:\n            otdi.append(s)\n        else:\n            r[s] = t\n    return r, otdi",
      '(lambda r: (len(r[0]), r[1]))(qosh_kop(__import__("lugat").LUGAT, [("gul", "flower"), ("kitob", "BOOK"), ("oy", "moon")]))', 'qosh_kop({}, [])', 'qosh_kop({"a": 1}, [("b", 2), ("b", 3)])', lv=2, files=LUGAT),
    PR("Tarjimon", "Kirishda bir nechta oʻzbekcha soʻz (har qatorda bittadan), oxirida `stop`. Har biri uchun `soʻz → tarjima` yoki `soʻz → ?` chiqaring (`lugat.py` dagi `LUGAT` dan foydalaning).",
      "from lugat import LUGAT\n\nwhile True:\n    s = input().strip()\n    if s == 'stop':\n        break\n    print(f'{s} → {LUGAT.get(s.lower(), \"?\")}')", "olma\nsuv\nmushuk\nstop", "Uy\nstop", "Kitob\nstop", lv=1, files=LUGAT),
    L("lc", "intersection-of-two-arrays"),
    L("lc", "uncommon-words-from-two-sentences"),
])

# ---------------------------------------------------------------- 14.10
TOPIC("am-sana-vaqt", "Sana va vaqt masalalari", "Yosh, kunlar farqi, muddatlar va jadval hisoblari (kitob: 17-§)", 30, r'''
## Eslatma
```py
from datetime import date, datetime, timedelta

d = date(2026, 10, 30)
print(d + timedelta(days=5))                 # 5 kundan keyin
print((date(2027, 1, 1) - d).days)           # orasidagi kunlar
print(d.weekday(), d.strftime("%d.%m.%Y"))   # 0 — dushanba
print(datetime.strptime("30.10.2026 14:05", "%d.%m.%Y %H:%M"))
```

> Mashqlarda "bugun" **argument** sifatida beriladi. Shunday qilib funksiya har kuni bir xil natija beradi va uni tekshirish oson. Haqiqiy dasturda `date.today()` ni uzatasiz.

## Yechilgan masala: aniq yosh (kitob, 17-§, 1-topshiriq)
Yil, oy va kunlarni "qarzga olib" hisoblaymiz — xuddi ustun boʻyicha ayirish kabi:

```py
import calendar
from datetime import date


def yosh(tugilgan, bugun):
    y = bugun.year - tugilgan.year
    m = bugun.month - tugilgan.month
    d = bugun.day - tugilgan.day
    if d < 0:
        m -= 1
        oy = bugun.month - 1 or 12
        yil = bugun.year if bugun.month > 1 else bugun.year - 1
        d += calendar.monthrange(yil, oy)[1]
    if m < 0:
        y -= 1
        m += 12
    return y, m, d


print(yosh(date(2005, 4, 18), date(2026, 10, 30)))
```

## Yechilgan masala: tushlikkacha qolgan vaqt (17-§, 3-topshiriq)
```py
from datetime import datetime, timedelta

hozir = datetime(2026, 10, 30, 13, 20)
tushlik = hozir.replace(hour=12, minute=0, second=0)
if tushlik <= hozir:
    tushlik += timedelta(days=1)            # bugungisi oʻtib ketdi — ertangi
print(tushlik - hozir)
```

!> Oylar har xil uzunlikda: `date(2026, 1, 31) + 1 oy` degan amal yoʻq. Kunlar bilan (`timedelta(days=...)`) yoki `calendar.monthrange` bilan ishlang.
''', [
    P('from datetime import date\nprint((date(2026, 3, 1) - date(2026, 2, 1)).days)', "30", "31", "1"),
    P('from datetime import date, timedelta\nprint(date(2024, 2, 28) + timedelta(days=1))', "2024-03-01", "2024-02-30", "Xato"),
    P('from datetime import date\nprint(date(2026, 10, 30).strftime("%d.%m.%y"))', "30.10.2026", "2026.10.30", "30/10/26"),
    Q("Ikki `date` obyektini ayirganda qanday natija chiqadi?", "`timedelta` — undan `.days` bilan kunlarni olish mumkin", "Butun son", "Yangi `date`", "Xato"),
    F("Aniq yosh", "`yosh(tugilgan, bugun)` — ikki `date` boʻyicha `(yil, oy, kun)` — darsdagi usulda (17-§, 1-topshiriq).",
      "import calendar\n\n\ndef yosh(tugilgan, bugun):\n    y = bugun.year - tugilgan.year\n    m = bugun.month - tugilgan.month\n    d = bugun.day - tugilgan.day\n    if d < 0:\n        m -= 1\n        oy = bugun.month - 1 or 12\n        yil = bugun.year if bugun.month > 1 else bugun.year - 1\n        d += calendar.monthrange(yil, oy)[1]\n    if m < 0:\n        y -= 1\n        m += 12\n    return y, m, d",
      "yosh(__import__('datetime').date(2005, 4, 18), __import__('datetime').date(2026, 10, 30))", "yosh(__import__('datetime').date(2010, 10, 30), __import__('datetime').date(2026, 10, 30))", "yosh(__import__('datetime').date(2000, 1, 31), __import__('datetime').date(2026, 3, 1))", lv=3),
    F("Oʻtgan vaqt", "`otgan(tugilgan, hozir)` — ikki `datetime` orasidagi farqni `(soatlar, daqiqalar, soniyalar)` koʻrinishida qaytarsin: soatlar — jami soat (kunlar ham soatga aylantiriladi) (17-§, 2-topshiriq).",
      "def otgan(tugilgan, hozir):\n    s = int((hozir - tugilgan).total_seconds())\n    h, q = divmod(s, 3600)\n    m, sec = divmod(q, 60)\n    return h, m, sec",
      "otgan(__import__('datetime').datetime(2026, 10, 29, 22, 0), __import__('datetime').datetime(2026, 10, 30, 1, 30, 15))", "otgan(__import__('datetime').datetime(2026, 1, 1), __import__('datetime').datetime(2026, 1, 1))", "otgan(__import__('datetime').datetime(2005, 4, 18, 6, 0), __import__('datetime').datetime(2026, 10, 30, 12, 0))[0]", lv=2),
    F("Hafta kuni nomi", "`kun_nomi(s)` — `\"dd.mm.yyyy\"` satridagi sananing oʻzbekcha hafta kuni nomi (`datetime.strptime` va `weekday()` bilan) (17-§, 4-topshiriq).",
      "from datetime import datetime\n\nKUNLAR = ['dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba', 'yakshanba']\n\n\ndef kun_nomi(s):\n    return KUNLAR[datetime.strptime(s, '%d.%m.%Y').weekday()]",
      'kun_nomi("30.10.2026")', 'kun_nomi("01.09.1991")', 'kun_nomi("31.02.2026")', lv=1),
    F("Kunlar farqi", "`orasi(a1, b1, c1, a2, b2, c2)` — ikki sana (kun, oy, yil) orasida necha kun oʻtgan (doim musbat) (17-§, 5-topshiriq).",
      "from datetime import date\n\n\ndef orasi(a1, b1, c1, a2, b2, c2):\n    return abs((date(c2, b2, a2) - date(c1, b1, a1)).days)",
      "orasi(1, 9, 1991, 30, 10, 2026)", "orasi(30, 10, 2026, 1, 1, 2026)", "orasi(1, 1, 2026, 1, 1, 2026)", lv=1),
    F("Tugʻilgan kungacha", "`qancha_qoldi(tugilgan, bugun)` — keyingi tugʻilgan kungacha necha kun (bugun boʻlsa `0`). 29-fevralda tugʻilganlar kabisa boʻlmagan yilda 1-martni nishonlaydi.",
      "from datetime import date\n\n\ndef qancha_qoldi(tugilgan, bugun):\n    def shu_yil(y):\n        try:\n            return date(y, tugilgan.month, tugilgan.day)\n        except ValueError:\n            return date(y, 3, 1)\n    k = shu_yil(bugun.year)\n    if k < bugun:\n        k = shu_yil(bugun.year + 1)\n    return (k - bugun).days",
      "qancha_qoldi(__import__('datetime').date(2005, 11, 5), __import__('datetime').date(2026, 10, 30))", "qancha_qoldi(__import__('datetime').date(2005, 10, 30), __import__('datetime').date(2026, 10, 30))", "qancha_qoldi(__import__('datetime').date(2004, 2, 29), __import__('datetime').date(2026, 10, 30))", "qancha_qoldi(__import__('datetime').date(2000, 1, 1), __import__('datetime').date(2026, 12, 31))", lv=2),
    F("Qolgan daqiqalar", "`qolgan(hozir, maqsad)` — `\"HH:MM\"` koʻrinishidagi vaqtlar: hozirdan maqsadgacha necha daqiqa (maqsad oʻtib ketgan boʻlsa — ertangi kungacha).",
      "def qolgan(hozir, maqsad):\n    m = lambda s: int(s[:2]) * 60 + int(s[3:])\n    return (m(maqsad) - m(hozir)) % 1440",
      'qolgan("09:30", "12:00")', 'qolgan("13:15", "12:00")', 'qolgan("12:00", "12:00")', lv=1),
    F("Navbatchilik", "`davomiylik(boshi, oxiri)` — `\"HH:MM\"` boshlanish va tugash (tunda tugashi mumkin) orasidagi vaqtni `\"Xs Yd\"` (soat, daqiqa) koʻrinishida qaytarsin.",
      "def davomiylik(boshi, oxiri):\n    m = lambda s: int(s[:2]) * 60 + int(s[3:])\n    d = (m(oxiri) - m(boshi)) % 1440\n    return f'{d // 60}s {d % 60}d'",
      'davomiylik("08:00", "17:30")', 'davomiylik("22:15", "06:00")', 'davomiylik("10:00", "10:00")', lv=1),
    F("Ish kunlarini qoʻshish", "`ish_kuni_qosh(sana, n)` — `sana` dan boshlab `n` ta ish kuni (dushanba–juma) oʻtgandan keyingi sana (ISO satr: `\"2026-11-02\"`). Masalan, juma + 1 ish kuni = dushanba.",
      "from datetime import timedelta\n\n\ndef ish_kuni_qosh(sana, n):\n    while n > 0:\n        sana += timedelta(days=1)\n        if sana.weekday() < 5:\n            n -= 1\n    return sana.isoformat()",
      "ish_kuni_qosh(__import__('datetime').date(2026, 10, 30), 1)", "ish_kuni_qosh(__import__('datetime').date(2026, 10, 30), 10)", "ish_kuni_qosh(__import__('datetime').date(2026, 10, 31), 0)", lv=2),
    F("Chiroyli sana", "`chiroyli(iso)` — `\"2026-10-30\"` → `\"30-oktabr 2026-yil, juma\"`.",
      "from datetime import date\n\nOYLAR = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr']\nKUNLAR = ['dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma', 'shanba', 'yakshanba']\n\n\ndef chiroyli(iso):\n    d = date.fromisoformat(iso)\n    return f'{d.day}-{OYLAR[d.month - 1]} {d.year}-yil, {KUNLAR[d.weekday()]}'",
      'chiroyli("2026-10-30")', 'chiroyli("1991-09-01")', 'chiroyli("2027-01-01")', lv=1),
    F("Muddat", "`muddat(berilgan, kunlar, bugun)` — kitob `berilgan` sanada `kunlar` muddatga berildi. `(qaytarish sanasi ISO satr, muddat oʻtganmi)` qaytarsin (`bugun` qaytarish sanasidan keyin boʻlsa — oʻtgan).",
      "from datetime import timedelta\n\n\ndef muddat(berilgan, kunlar, bugun):\n    q = berilgan + timedelta(days=kunlar)\n    return q.isoformat(), bugun > q",
      "muddat(__import__('datetime').date(2026, 10, 1), 14, __import__('datetime').date(2026, 10, 30))", "muddat(__import__('datetime').date(2026, 10, 20), 14, __import__('datetime').date(2026, 10, 30))", "muddat(__import__('datetime').date(2026, 10, 16), 14, __import__('datetime').date(2026, 10, 30))", lv=1),
    F("Oy oxiri", "`oy_oxiri(y, m)` — oyning oxirgi sanasi (ISO satr): keyingi oyning 1-kunidan bir kun ayiring.",
      "from datetime import date, timedelta\n\n\ndef oy_oxiri(y, m):\n    keyingi = date(y + m // 12, m % 12 + 1, 1)\n    return (keyingi - timedelta(days=1)).isoformat()",
      "oy_oxiri(2026, 2)", "oy_oxiri(2024, 2)", "oy_oxiri(2026, 12)", "oy_oxiri(2026, 4)", lv=2),
    F("Toshkent vaqti", "`toshkent(utc)` — `\"YYYY-MM-DD HH:MM\"` UTC vaqtini Toshkent vaqtiga (UTC+5) oʻtkazib, shu formatda qaytarsin.",
      "from datetime import datetime, timedelta\n\n\ndef toshkent(utc):\n    t = datetime.strptime(utc, '%Y-%m-%d %H:%M') + timedelta(hours=5)\n    return t.strftime('%Y-%m-%d %H:%M')",
      'toshkent("2026-10-30 07:00")', 'toshkent("2026-12-31 21:30")', 'toshkent("2024-02-28 20:00")', lv=1),
    F("Dam olish kunlari", "`dam_olish(y, m)` — oydagi shanba va yakshanba kunlari soni (`date.weekday()` bilan).",
      "from datetime import date, timedelta\n\n\ndef dam_olish(y, m):\n    d, n = date(y, m, 1), 0\n    while d.month == m:\n        n += d.weekday() >= 5\n        d += timedelta(days=1)\n    return n",
      "dam_olish(2026, 10)", "dam_olish(2026, 2)", "dam_olish(2024, 12)", lv=1),
    PR("Ikki sana orasida", "Kirishda ikki qatorda `dd.mm.yyyy` koʻrinishidagi sanalar. Ular orasidagi kunlar sonini chiqaring (doim musbat).",
      "from datetime import datetime\n\na = datetime.strptime(input().strip(), '%d.%m.%Y')\nb = datetime.strptime(input().strip(), '%d.%m.%Y')\nprint(abs((b - a).days))", "01.09.1991\n30.10.2026", "30.10.2026\n01.01.2026", "29.02.2024\n01.03.2024", lv=1),
    L("lc", "number-of-days-between-two-dates"),
    L("lc", "day-of-the-year"),
])

# ---------------------------------------------------------------- 14.11
TOPIC("am-oop", "OOP loyihalar", "Sana, Vaqt, Toʻrtburchak, Poezd jadvali va boshqa sinflar (kitob: 18-§)", 40, r'''
Kitobning 18-§ topshiriqlari har bir masalani **sinf** sifatida qurishni talab qiladi: maʼlumotlar — atributlar, amallar — metodlar. Ikkita topshiriqda esa **vorislik** kerak: bazaviy sinf (`Sana`, `Vaqt`) va hosila sinf (`Dost`, `Poezd`).

## Yechilgan masala: Sana sinfi (18-§, 1-topshiriq)
```py
from datetime import date, timedelta


class Sana:
    def __init__(self, kun, oy, yil):
        self.kun, self.oy, self.yil = kun, oy, yil

    def kabisami(self):
        y = self.yil
        return y % 4 == 0 and y % 100 != 0 or y % 400 == 0

    def surish(self, n=5):
        d = date(self.yil, self.oy, self.kun) + timedelta(days=n)
        return Sana(d.day, d.month, d.year)

    def __str__(self):
        return f"{self.kun:02d}.{self.oy:02d}.{self.yil}"


s = Sana(27, 2, 2024)
print(s, s.kabisami(), s.surish(), s.surish(-30))
```

> `surish` asl obyektni oʻzgartirmaydi — **yangi** `Sana` qaytaradi. Bunday "oʻzgarmas" obyektlar bilan ishlash xavfsizroq.

## Yechilgan masala: vorislik (18-§, 4-topshiriq)
```py
from datetime import date


class Sana:
    def __init__(self, kun, oy, yil):
        self.kun, self.oy, self.yil = kun, oy, yil


class Dost(Sana):
    def __init__(self, fish, kun, oy, yil):
        super().__init__(kun, oy, yil)
        self.fish = fish

    def qolgan_kun(self, bugun):
        k = date(bugun.year, self.oy, self.kun)
        if k < bugun:
            k = date(bugun.year + 1, self.oy, self.kun)
        return (k - bugun).days


d = Dost("Karimova Madina", 5, 11, 2005)
print(d.fish, "—", d.qolgan_kun(date(2026, 10, 30)), "kun qoldi")
```

## Operatorlarni qayta yuklash (kitob, 18.7)
```py
class Vektor:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, o):
        return Vektor(self.x + o.x, self.y + o.y)

    def __mul__(self, k):
        return Vektor(self.x * k, self.y * k)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __repr__(self):
        return f"Vektor({self.x}, {self.y})"


v = Vektor(3, 4)
print(v + Vektor(1, 1), v * 2, abs(v))
```
''', [
    P('class A:\n    def __init__(self):\n        self.x = 1\n\n\nclass B(A):\n    def __init__(self):\n        self.y = 2\n\n\nprint(hasattr(B(), "x"))', "True", "1", "Xato",
      why="`B.__init__` da `super().__init__()` chaqirilmagan — `A` dagi `self.x = 1` hech qachon bajarilmaydi."),
    P('class S:\n    soni = 0\n\n    def __init__(self):\n        S.soni += 1\n\n\nS(); S(); S()\nprint(S.soni)', "0", "1", "Xato"),
    P('class K:\n    def __init__(self, n):\n        self.n = n\n\n    def __eq__(self, o):\n        return self.n == o.n\n\n\nprint(K(1) == K(1), K(1) is K(1))', "True True", "False False", "Xato"),
    Q("Hosila sinfda bazaviy sinf konstruktorini chaqirish uchun nima yoziladi?", "`super().__init__(...)`", "`base()`", "`self.__init__()`", "`parent.init()`"),
    F("Sana", "`Sana(kun, oy, yil)`: `kabisami()`; `surish(n=5)` — `n` kun keyingi **yangi** `Sana`; `str()` → `\"dd.mm.yyyy\"` (18-§, 1-topshiriq).",
      "from datetime import date, timedelta\n\n\nclass Sana:\n    def __init__(self, kun, oy, yil):\n        self.kun, self.oy, self.yil = kun, oy, yil\n\n    def kabisami(self):\n        y = self.yil\n        return y % 4 == 0 and y % 100 != 0 or y % 400 == 0\n\n    def surish(self, n=5):\n        d = date(self.yil, self.oy, self.kun) + timedelta(days=n)\n        return Sana(d.day, d.month, d.year)\n\n    def __str__(self):\n        return f'{self.kun:02d}.{self.oy:02d}.{self.yil}'",
      "str(Sana(27, 2, 2024).surish())", "Sana(1, 1, 1900).kabisami()", "str(Sana(30, 10, 2026))", "(s := Sana(31, 12, 2026), str(s.surish(1)), str(s))[1:]", lv=2),
    F("Vaqt", "`Vaqt(soat, daqiqa, soniya)`: `yarim_tungacha()` — 24:00:00 gacha qolgan **toʻliq daqiqalar**; `qosh(k)` — `k` daqiqa qoʻshilgan yangi `Vaqt` (sutka aylanadi); `str()` → `\"HH:MM:SS\"` (18-§, 2-topshiriq).",
      "class Vaqt:\n    def __init__(self, soat, daqiqa, soniya=0):\n        self.s = (soat * 3600 + daqiqa * 60 + soniya) % 86400\n\n    def yarim_tungacha(self):\n        return (86400 - self.s) // 60\n\n    def qosh(self, k):\n        t = (self.s + k * 60) % 86400\n        return Vaqt(t // 3600, t // 60 % 60, t % 60)\n\n    def __str__(self):\n        return f'{self.s // 3600:02d}:{self.s // 60 % 60:02d}:{self.s % 60:02d}'",
      "Vaqt(22, 30, 0).yarim_tungacha()", "str(Vaqt(23, 50, 15).qosh(25))", "Vaqt(0, 0, 1).yarim_tungacha()", "str(Vaqt(9, 5, 7))", lv=2),
    F("Toʻgʻri toʻrtburchak", "`Turtburchak(x1, y1, x2, y2)` (qarama-qarshi uchlar istalgan tartibda): `yuza()`, `perimetr()`, `ichidami(x, y)` (chegara bilan), `chiz()` — eni × boʻyi oʻlchamli `#` ramka satrlari roʻyxati (ichi boʻsh joy) (18-§, 3-topshiriq).",
      "class Turtburchak:\n    def __init__(self, x1, y1, x2, y2):\n        self.x1, self.x2 = sorted((x1, x2))\n        self.y1, self.y2 = sorted((y1, y2))\n        self.en, self.boy = self.x2 - self.x1, self.y2 - self.y1\n\n    def yuza(self):\n        return self.en * self.boy\n\n    def perimetr(self):\n        return 2 * (self.en + self.boy)\n\n    def ichidami(self, x, y):\n        return self.x1 <= x <= self.x2 and self.y1 <= y <= self.y2\n\n    def chiz(self):\n        if self.boy == 1:\n            return ['#' * self.en]\n        return ['#' * self.en] + ['#' + ' ' * (self.en - 2) + '#'] * (self.boy - 2) + ['#' * self.en]",
      "(t := Turtburchak(4, 3, 0, 0), t.yuza(), t.perimetr())[1:]", "Turtburchak(0, 0, 4, 3).ichidami(4, 1)", "Turtburchak(0, 0, 5, 3).chiz()", "Turtburchak(0, 0, 2, 2).ichidami(3, 1)", lv=2),
    F("Doʻstlar", "`Sana(kun, oy, yil)` bazaviy va `Dost(fish, kun, oy, yil)` hosila sinf; `qolgan_kun(bugun)` — (`bugun` — `date`) doʻstning navbatdagi tugʻilgan kunigacha kunlar (bugun boʻlsa 0) (18-§, 4-topshiriq).",
      "from datetime import date\n\n\nclass Sana:\n    def __init__(self, kun, oy, yil):\n        self.kun, self.oy, self.yil = kun, oy, yil\n\n\nclass Dost(Sana):\n    def __init__(self, fish, kun, oy, yil):\n        super().__init__(kun, oy, yil)\n        self.fish = fish\n\n    def qolgan_kun(self, bugun):\n        k = date(bugun.year, self.oy, self.kun)\n        if k < bugun:\n            k = date(bugun.year + 1, self.oy, self.kun)\n        return (k - bugun).days",
      "Dost('Madina', 5, 11, 2005).qolgan_kun(__import__('datetime').date(2026, 10, 30))", "Dost('Ali', 30, 10, 2000).qolgan_kun(__import__('datetime').date(2026, 10, 30))", "Dost('Vali', 1, 1, 1999).qolgan_kun(__import__('datetime').date(2026, 10, 30))", "issubclass(Dost, Sana)", lv=2),
    F("Poezdlar jadvali", "`Vaqt(soat, daqiqa)` bazaviy sinf (`daqiqalar()` — kun boshidan daqiqalar) va `Poezd(raqam, soat, daqiqa)` hosila sinf. `Jadval` sinfi: `qosh(poezd)`, `qolgan(raqam, hozir)` — `hozir` (`Vaqt`) dan shu poezd joʻnashigacha daqiqalar (ketib boʻlgan boʻlsa ertangi); poezd yoʻq boʻlsa `KeyError` (18-§, 5-topshiriq).",
      "class Vaqt:\n    def __init__(self, soat, daqiqa):\n        self.soat, self.daqiqa = soat, daqiqa\n\n    def daqiqalar(self):\n        return self.soat * 60 + self.daqiqa\n\n\nclass Poezd(Vaqt):\n    def __init__(self, raqam, soat, daqiqa):\n        super().__init__(soat, daqiqa)\n        self.raqam = raqam\n\n\nclass Jadval:\n    def __init__(self):\n        self.p = {}\n\n    def qosh(self, poezd):\n        self.p[poezd.raqam] = poezd\n\n    def qolgan(self, raqam, hozir):\n        return (self.p[raqam].daqiqalar() - hozir.daqiqalar()) % 1440",
      "(j := Jadval(), j.qosh(Poezd(762, 8, 15)), j.qosh(Poezd(4, 21, 0)), j.qolgan(762, Vaqt(7, 40)), j.qolgan(4, Vaqt(22, 0)))[3:]", "(j := Jadval(), j.qolgan(1, Vaqt(0, 0)))[-1]", "issubclass(Poezd, Vaqt)", lv=3),
    F("Kasr", "`Kasr(surat, maxraj)` — avtomatik qisqaradi (maxraj musbat). `+`, `*`, `==` operatorlari va `str()` → `\"a/b\"` (maxraj 1 boʻlsa faqat `\"a\"`) (18.7 — operatorlarni qayta yuklash).",
      "from math import gcd\n\n\nclass Kasr:\n    def __init__(self, a, b):\n        g = gcd(a, b) * (-1 if b < 0 else 1)\n        self.a, self.b = a // g, b // g\n\n    def __add__(self, o):\n        return Kasr(self.a * o.b + o.a * self.b, self.b * o.b)\n\n    def __mul__(self, o):\n        return Kasr(self.a * o.a, self.b * o.b)\n\n    def __eq__(self, o):\n        return (self.a, self.b) == (o.a, o.b)\n\n    def __str__(self):\n        return str(self.a) if self.b == 1 else f'{self.a}/{self.b}'",
      "str(Kasr(1, 2) + Kasr(1, 3))", "str(Kasr(2, 3) * Kasr(3, 4))", "Kasr(2, 4) == Kasr(1, 2)", "str(Kasr(3, -6))", "str(Kasr(1, 2) + Kasr(1, 2))", lv=2),
    F("Vektor", "`Vektor(x, y)`: `+`, `-`, `*` (songa koʻpaytirish), `abs()` (uzunlik), `==` va `repr()` → `\"Vektor(x, y)\"`.",
      "class Vektor:\n    def __init__(self, x, y):\n        self.x, self.y = x, y\n\n    def __add__(self, o):\n        return Vektor(self.x + o.x, self.y + o.y)\n\n    def __sub__(self, o):\n        return Vektor(self.x - o.x, self.y - o.y)\n\n    def __mul__(self, k):\n        return Vektor(self.x * k, self.y * k)\n\n    def __abs__(self):\n        return (self.x ** 2 + self.y ** 2) ** 0.5\n\n    def __eq__(self, o):\n        if not isinstance(o, Vektor):\n            return NotImplemented\n        return (self.x, self.y) == (o.x, o.y)\n\n    def __repr__(self):\n        return f'Vektor({self.x}, {self.y})'",
      "repr(Vektor(1, 2) + Vektor(3, 4))", "repr(Vektor(5, 5) - Vektor(1, 2))", "abs(Vektor(3, 4) * 2)", "Vektor(1, 1) == Vektor(1, 1)", lv=1),
    F("Abstrakt shakllar", "`Shakl(ABC)` — abstrakt `yuza()` metodi bilan. `Doira(r)` va `Kvadrat(a)` uni amalga oshirsin. `jami(shakllar)` — yuzalar yigʻindisi (2 xona). `Shakl()` yaratib boʻlmasin (18.8).",
      "import math\nfrom abc import ABC, abstractmethod\n\n\nclass Shakl(ABC):\n    @abstractmethod\n    def yuza(self):\n        pass\n\n\nclass Doira(Shakl):\n    def __init__(self, r):\n        self.r = r\n\n    def yuza(self):\n        return math.pi * self.r ** 2\n\n\nclass Kvadrat(Shakl):\n    def __init__(self, a):\n        self.a = a\n\n    def yuza(self):\n        return self.a ** 2\n\n\ndef jami(shakllar):\n    return round(sum(s.yuza() for s in shakllar), 2)",
      "jami([Doira(1), Kvadrat(2)])", "jami([])", "Shakl()", "isinstance(Kvadrat(1), Shakl)", lv=2),
    F("Ball xususiyati", "`Talaba(ism, ball)` — `ball` `@property` boʻlsin: `0..100` dan tashqari qiymat berilsa (konstruktorda ham) `ValueError`. `baho` xususiyati: 86+ → 5, 71+ → 4, 56+ → 3, aks holda 2 (18.10).",
      "class Talaba:\n    def __init__(self, ism, ball):\n        self.ism = ism\n        self.ball = ball\n\n    @property\n    def ball(self):\n        return self._ball\n\n    @ball.setter\n    def ball(self, v):\n        if not 0 <= v <= 100:\n            raise ValueError('ball 0..100 boʻlsin')\n        self._ball = v\n\n    @property\n    def baho(self):\n        b = self._ball\n        return 5 if b >= 86 else 4 if b >= 71 else 3 if b >= 56 else 2",
      "Talaba('Ali', 90).baho", "Talaba('Vali', 150)", "(t := Talaba('G', 60), setattr(t, 'ball', 75), t.baho)[-1]", "(t := Talaba('G', 60), setattr(t, 'ball', -1))", lv=2),
    F("Kutubxona", "`Kutubxona`: `qosh(nom)`; `ber(nom)` — kitob yoʻq boʻlsa `KeyError`, allaqachon berilgan boʻlsa `ValueError`; `qaytar(nom)`; `bor()` — javondagi kitoblar (alifbo tartibida).",
      "class Kutubxona:\n    def __init__(self):\n        self.kitoblar = {}\n\n    def qosh(self, nom):\n        self.kitoblar[nom] = True\n\n    def ber(self, nom):\n        if nom not in self.kitoblar:\n            raise KeyError(nom)\n        if not self.kitoblar[nom]:\n            raise ValueError(f'{nom} berilgan')\n        self.kitoblar[nom] = False\n\n    def qaytar(self, nom):\n        self.kitoblar[nom] = True\n\n    def bor(self):\n        return sorted(k for k, v in self.kitoblar.items() if v)",
      "(k := Kutubxona(), k.qosh('Sarob'), k.qosh('Alpomish'), k.ber('Sarob'), k.bor())[-1]", "(k := Kutubxona(), k.qosh('A'), k.ber('A'), k.ber('A'))", "(k := Kutubxona(), k.ber('Yoq'))", "(k := Kutubxona(), k.qosh('A'), k.ber('A'), k.qaytar('A'), k.bor())[-1]", lv=2),
    F("Navbat sinfi", "`Navbat` — maxsus metodlar bilan: `qosh(x)`, `ol()` (boʻsh boʻlsa `IndexError`), `len()`, `in` operatori va `for` bilan aylanish (18.6).",
      "class Navbat:\n    def __init__(self):\n        self._e = []\n\n    def qosh(self, x):\n        self._e.append(x)\n\n    def ol(self):\n        if not self._e:\n            raise IndexError('navbat boʻsh')\n        return self._e.pop(0)\n\n    def __len__(self):\n        return len(self._e)\n\n    def __contains__(self, x):\n        return x in self._e\n\n    def __iter__(self):\n        return iter(self._e)",
      "(n := Navbat(), n.qosh('Ali'), n.qosh('Vali'), n.ol(), len(n), 'Vali' in n, list(n))[3:]", "Navbat().ol()", "len(Navbat())", lv=2),
    F("Savat", "`Mahsulot(nom, narx)` va `Savat`: `qosh(mahsulot, soni=1)`, `jami()`, `chegirma(foiz)` — chegirmali jami (butun son). Bir xil mahsulot qayta qoʻshilsa soni oshsin.",
      "class Mahsulot:\n    def __init__(self, nom, narx):\n        self.nom, self.narx = nom, narx\n\n\nclass Savat:\n    def __init__(self):\n        self.q = {}\n\n    def qosh(self, m, soni=1):\n        n = self.q.get(m.nom, (m, 0))[1]\n        self.q[m.nom] = (m, n + soni)\n\n    def jami(self):\n        return sum(m.narx * n for m, n in self.q.values())\n\n    def chegirma(self, foiz):\n        return self.jami() * (100 - foiz) // 100",
      "(s := Savat(), s.qosh(Mahsulot('Non', 4000), 2), s.qosh(Mahsulot('Sut', 12000)), s.jami())[-1]", "(s := Savat(), n := Mahsulot('Non', 4000), s.qosh(n), s.qosh(n, 3), s.jami())[-1]", "(s := Savat(), s.qosh(Mahsulot('A', 9999)), s.chegirma(10))[-1]", "Savat().jami()", lv=2),
    F("Obyektlar soni", "`Mashina(rusum)` — sinf atributi `soni` yaratilgan mashinalarni sanasin; `@classmethod` `yangi_ok(cls)` — `\"Nexia\"` rusumli mashina yaratsin; `@staticmethod` `raqammi(s)` — davlat raqami `\"01A123BC\"` formatidami (2 raqam, harf, 3 raqam, 2 harf).",
      "import re\n\n\nclass Mashina:\n    soni = 0\n\n    def __init__(self, rusum):\n        self.rusum = rusum\n        Mashina.soni += 1\n\n    @classmethod\n    def yangi_ok(cls):\n        return cls('Nexia')\n\n    @staticmethod\n    def raqammi(s):\n        return bool(re.fullmatch(r'\\d{2}[A-Z]\\d{3}[A-Z]{2}', s))",
      "(a := Mashina.soni, Mashina('Malibu'), Mashina.yangi_ok(), Mashina.soni - a)[-1]", "Mashina.yangi_ok().rusum", "Mashina.raqammi('01A123BC')", "Mashina.raqammi('1A123BC')", lv=2),
    F("Koʻphad", "`Kophad(koef)` — koeffitsientlar roʻyxati `[a0, a1, a2, ...]` (`a0 + a1·x + a2·x² + ...`). `daraja()` — eng katta nolmas koeffitsient darajasi; `k(x)` kabi chaqirish (`__call__`) — qiymat (Horner usuli); `+` — ikki koʻphad yigʻindisi (yangi `Kophad`); `koef` atributi.",
      "class Kophad:\n    def __init__(self, koef):\n        self.koef = list(koef)\n\n    def daraja(self):\n        for i in range(len(self.koef) - 1, -1, -1):\n            if self.koef[i]:\n                return i\n        return 0\n\n    def __call__(self, x):\n        r = 0\n        for a in reversed(self.koef):\n            r = r * x + a\n        return r\n\n    def __add__(self, o):\n        n = max(len(self.koef), len(o.koef))\n        a = self.koef + [0] * (n - len(self.koef))\n        b = o.koef + [0] * (n - len(o.koef))\n        return Kophad([x + y for x, y in zip(a, b)])",
      "Kophad([1, 2, 3])(2)", "Kophad([1, 0, 3, 0]).daraja()", "(Kophad([1, 2]) + Kophad([0, 0, 5])).koef", "Kophad([]).daraja()", lv=2),
    L("exercism", "clock"),
    L("exercism", "bank-account"),
])

# ---------------------------------------------------------------- 14.12
TOPIC("am-baza", "Maʼlumotlar bazasi loyihalari", "Oʻquvchilar, doʻkon, apteka va ombor bazalari (kitob: 19-§)", 40, r'''
Kitobning 19-§ topshiriqlari — kichik "haqiqiy" tizimlar: oʻquvchilar roʻyxati, doʻkon, apteka va ombor. Mashqlarda `baza.py` dagi `yarat()` funksiyasi xotirada shunday baza yaratib beradi (🔒 tabda koʻring). Har bir funksiya argument sifatida tayyor ulanishni (`db`) oladi.

## Eslatma: sqlite3 bilan ishlash tartibi
```py
import sqlite3

db = sqlite3.connect(":memory:")            # yoki "maktab.db" — faylga
db.execute("CREATE TABLE tovar (id INTEGER PRIMARY KEY, nom TEXT, narx REAL, miqdor REAL)")
db.executemany("INSERT INTO tovar (nom, narx, miqdor) VALUES (?, ?, ?)",
               [("Non", 4000, 50), ("Sut", 12000, 20), ("Guruch", 18000, 35.5)])
db.commit()                                 # oʻzgarishlarni saqlash

print(db.execute("SELECT SUM(narx * miqdor) FROM tovar").fetchone()[0])
for nom, jami in db.execute("SELECT nom, narx * miqdor FROM tovar ORDER BY 2 DESC"):
    print(f"{nom:<8} {jami:>10,.0f}")
```

## ? belgisi — xavfsiz soʻrov
Foydalanuvchi kiritgan qiymatni SQL matniga **hech qachon** f-satr bilan qoʻshmang:

```py
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE f (ism TEXT)")
db.executemany("INSERT INTO f VALUES (?)", [("Ali",), ("Vali",)])

kirish = "x' OR '1'='1"
xavfli = db.execute(f"SELECT COUNT(*) FROM f WHERE ism = '{kirish}'").fetchone()[0]
xavfsiz = db.execute("SELECT COUNT(*) FROM f WHERE ism = ?", (kirish,)).fetchone()[0]
print("f-satr bilan:", xavfli, "| ? bilan:", xavfsiz)
```

> Bu **SQL injection** deb ataladi: f-satrli soʻrov `OR '1'='1'` tufayli **hamma** qatorni qaytardi. `?` esa qiymatni oddiy matn sifatida uzatadi.

## Sanalar bilan (kitob, 19.9)
SQLite sanani `"YYYY-MM-DD"` matni sifatida saqlaydi — bu format alifbo boʻyicha ham toʻgʻri saralanadi:

```py
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE o (ism TEXT, tugilgan TEXT)")
db.executemany("INSERT INTO o VALUES (?, ?)", [("Madina", "2011-03-15"), ("Sardor", "2009-07-21")])
print(db.execute("SELECT ism, strftime('%Y', tugilgan) FROM o ORDER BY tugilgan").fetchall())
```

## Tranzaksiya
Bir nechta oʻzgarish **hammasi birga** bajarilishi kerak boʻlsa, `with db:` bloki xato chiqqanda hammasini bekor qiladi (rollback):

```py
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE h (ism TEXT, pul INTEGER CHECK (pul >= 0))")
db.executemany("INSERT INTO h VALUES (?, ?)", [("A", 100), ("B", 0)])
db.commit()
try:
    with db:
        db.execute("UPDATE h SET pul = pul + 500 WHERE ism = 'B'")
        db.execute("UPDATE h SET pul = pul - 500 WHERE ism = 'A'")   # CHECK buziladi
except sqlite3.IntegrityError:
    print("Oʻtkazma bekor qilindi")
print(db.execute("SELECT * FROM h").fetchall())
```
''', [
    P('import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE t (n INTEGER)")\ndb.executemany("INSERT INTO t VALUES (?)", [(5,), (3,), (9,)])\nprint(db.execute("SELECT MAX(n), COUNT(*) FROM t").fetchone())', "[9, 3]", "(9, 17)", "9 3"),
    P('import sqlite3\ndb = sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE t (n INTEGER)")\nc = db.execute("INSERT INTO t VALUES (1), (2), (3)")\nprint(c.rowcount)', "1", "0", "None"),
    P('import sqlite3\ndb = sqlite3.connect(":memory:")\nprint(db.execute("SELECT 7 / 2, 7 / 2.0").fetchone())', "(3.5, 3.5)", "(3, 3)", "Xato"),
    Q("Foydalanuvchi kiritgan qiymatni SQL soʻroviga qanday qoʻyish kerak?", "`?` belgisi va alohida parametrlar korteji bilan", "f-satr bilan: `f\"... = '{qiymat}'\"`", "`+` bilan satrlarni ulab", "`%` formatlash bilan"),
    F("Oʻrtacha yosh", "`ortacha_yosh(db, bugun)` — `oquvchi` jadvalidagi oʻquvchilarning `bugun` (`date`) holatidagi toʻliq yillardagi oʻrtacha yoshi, 1 xona (19-§, 1-topshiriq).",
      "from datetime import date\n\n\ndef ortacha_yosh(db, bugun):\n    yoshlar = []\n    for (t,) in db.execute('SELECT tugilgan FROM oquvchi'):\n        d = date.fromisoformat(t)\n        yoshlar.append(bugun.year - d.year - ((bugun.month, bugun.day) < (d.month, d.day)))\n    return round(sum(yoshlar) / len(yoshlar), 1)",
      "ortacha_yosh(__import__('baza').yarat(), __import__('datetime').date(2026, 10, 30))", "ortacha_yosh(__import__('baza').yarat(), __import__('datetime').date(2030, 1, 1))", "ortacha_yosh(__import__('baza').yarat(), __import__('datetime').date(2026, 3, 15))", lv=2, files=BAZA),
    F("Doʻkon qiymati", "`dokon_jami(db)` — doʻkondagi tovarlarning umumiy qiymati `SUM(narx * miqdor)` (19-§, 2-topshiriq).",
      "def dokon_jami(db):\n    return db.execute('SELECT SUM(narx * miqdor) FROM dokon').fetchone()[0]",
      "dokon_jami(__import__('baza').yarat())", "(db := __import__('baza').yarat(), db.execute('DELETE FROM dokon'), dokon_jami(db))[-1]", "(db := __import__('baza').yarat(), db.execute(\"DELETE FROM dokon WHERE nom != 'Non'\"), dokon_jami(db))[-1]", lv=1, files=BAZA),
    F("Dori haqida", "`dori(db, nom)` — dori haqidagi maʼlumot lugʻati `{\"dori\", \"birlik\", \"narx\", \"miqdor\", \"jami\"}` (nom katta-kichik farqsiz, `?` bilan); topilmasa `None` (19-§, 3-topshiriq).",
      "def dori(db, nom):\n    r = db.execute('SELECT dori, birlik, narx, miqdor FROM apteka WHERE lower(dori) = lower(?)', (nom,)).fetchone()\n    if r is None:\n        return None\n    return {'dori': r[0], 'birlik': r[1], 'narx': r[2], 'miqdor': r[3], 'jami': r[2] * r[3]}",
      "dori(__import__('baza').yarat(), 'ibuprofen')", "dori(__import__('baza').yarat(), 'Aspirin')", "dori(__import__('baza').yarat(), \"x' OR '1'='1\")", lv=2, files=BAZA),
    F("Masʼul shaxs", "`masul(db, inventar)` — soʻralgan inventarga masʼul shaxs; yoʻq boʻlsa `\"topilmadi\"` (19-§, 4-topshiriq).",
      "def masul(db, inventar):\n    r = db.execute('SELECT masul FROM ombor WHERE inventar = ?', (inventar,)).fetchone()\n    return r[0] if r else 'topilmadi'",
      "masul(__import__('baza').yarat(), 'Proyektor')", "masul(__import__('baza').yarat(), 'Kompyuter')", "masul(__import__('baza').yarat(), 'Stul')", lv=1, files=BAZA),
    F("Ombor bahosi", "`ombor(db)` — `(umumiy baho, eng qimmat pozitsiya nomi)`: umumiy baho — `SUM(narx * miqdor)`, eng qimmat — `narx * miqdor` eng katta boʻlgan inventar (19-§, 5-topshiriq).",
      "def ombor(db):\n    jami = db.execute('SELECT SUM(narx * miqdor) FROM ombor').fetchone()[0]\n    top = db.execute('SELECT inventar FROM ombor ORDER BY narx * miqdor DESC LIMIT 1').fetchone()[0]\n    return jami, top",
      "ombor(__import__('baza').yarat())", "(db := __import__('baza').yarat(), db.execute(\"DELETE FROM ombor WHERE inventar = 'Stul'\"), ombor(db))[-1]", "(db := __import__('baza').yarat(), db.execute(\"UPDATE ombor SET miqdor = 100 WHERE inventar = 'Doska'\"), ombor(db))[-1]", lv=2, files=BAZA),
    F("Jadval bormi?", "`bormi(db, jadval)` — bazada shunday nomli jadval bormi (`sqlite_master` orqali) (19.7).",
      "def bormi(db, jadval):\n    return db.execute(\"SELECT COUNT(*) FROM sqlite_master WHERE type = 'table' AND name = ?\", (jadval,)).fetchone()[0] == 1",
      "bormi(__import__('baza').yarat(), 'apteka')", "bormi(__import__('baza').yarat(), 'kassa')", "(db := __import__('baza').yarat(), db.execute('DROP TABLE apteka'), bormi(db, 'apteka'))[-1]", lv=1, files=BAZA),
    F("Tovar qoʻshish", "`qosh(db, nom, birlik, narx, miqdor)` — doʻkonga yangi tovar qoʻshib, uning `id` sini qaytarsin (`lastrowid`).",
      "def qosh(db, nom, birlik, narx, miqdor):\n    c = db.execute('INSERT INTO dokon (nom, birlik, narx, miqdor) VALUES (?, ?, ?, ?)', (nom, birlik, narx, miqdor))\n    db.commit()\n    return c.lastrowid",
      "qosh(__import__('baza').yarat(), 'Tuz', 'kg', 3000, 15)", "(db := __import__('baza').yarat(), qosh(db, 'A', 'dona', 1, 1), qosh(db, 'B', 'dona', 2, 2))[1:]", "(db := __import__('baza').yarat(), qosh(db, 'Tuz', 'kg', 3000, 15), db.execute('SELECT COUNT(*) FROM dokon').fetchone()[0])[-1]", lv=1, files=BAZA),
    F("Narxni oshirish", "`oshir(db, foiz, birlik)` — shu birlikdagi tovarlar narxini `foiz` % ga oshirsin; `(oʻzgargan qatorlar soni, yangi umumiy qiymat)` qaytarsin.",
      "def oshir(db, foiz, birlik):\n    c = db.execute('UPDATE dokon SET narx = narx * (1 + ? / 100.0) WHERE birlik = ?', (foiz, birlik))\n    db.commit()\n    return c.rowcount, db.execute('SELECT SUM(narx * miqdor) FROM dokon').fetchone()[0]",
      "oshir(__import__('baza').yarat(), 10, 'kg')", "oshir(__import__('baza').yarat(), 50, 'tonna')", "oshir(__import__('baza').yarat(), 0, 'dona')", lv=2, files=BAZA),
    F("Sinflar boʻyicha", "`sinflar(db)` — har bir sinfda nechta oʻquvchi: `[(sinf, soni), ...]` sinf boʻyicha (`GROUP BY`).",
      "def sinflar(db):\n    return db.execute('SELECT sinf, COUNT(*) FROM oquvchi GROUP BY sinf ORDER BY sinf').fetchall()",
      "sinflar(__import__('baza').yarat())", "(db := __import__('baza').yarat(), db.execute('DELETE FROM oquvchi WHERE sinf = 9'), sinflar(db))[-1]", "(db := __import__('baza').yarat(), db.execute(\"INSERT INTO oquvchi (familiya, ism, sinf) VALUES ('X', 'Y', 5)\"), sinflar(db))[-1]", lv=1, files=BAZA),
    F("Eng qimmat dorilar", "`qimmat(db, n)` — narxi boʻyicha eng qimmat `n` ta dori nomi (kamayish tartibida), **faqat bor** (`miqdor > 0`) dorilar.",
      "def qimmat(db, n):\n    return [r[0] for r in db.execute('SELECT dori FROM apteka WHERE miqdor > 0 ORDER BY narx DESC LIMIT ?', (n,))]",
      "qimmat(__import__('baza').yarat(), 2)", "qimmat(__import__('baza').yarat(), 10)", "qimmat(__import__('baza').yarat(), 0)", lv=1, files=BAZA),
    F("Qidiruv", "`qidir(db, matn)` — familiya yoki ismida `matn` (katta-kichik farqsiz) uchragan oʻquvchilarning `\"Familiya Ism\"` roʻyxati, familiya boʻyicha tartibda. `LIKE` va `?` dan foydalaning.",
      "def qidir(db, matn):\n    q = f'%{matn}%'\n    return [f'{f} {i}' for f, i in db.execute('SELECT familiya, ism FROM oquvchi WHERE familiya LIKE ? OR ism LIKE ? ORDER BY familiya', (q, q))]",
      "qidir(__import__('baza').yarat(), 'ov')", "qidir(__import__('baza').yarat(), 'MADINA')", "qidir(__import__('baza').yarat(), \"' OR 1=1 --\")", lv=2, files=BAZA),
    F("Tugagan dorilarni oʻchirish", "`tozala(db, chegara)` — miqdori `chegara` dan kam dorilarni oʻchirib, oʻchirilganlar sonini qaytarsin.",
      "def tozala(db, chegara):\n    c = db.execute('DELETE FROM apteka WHERE miqdor < ?', (chegara,))\n    db.commit()\n    return c.rowcount",
      "tozala(__import__('baza').yarat(), 1)", "tozala(__import__('baza').yarat(), 20)", "(db := __import__('baza').yarat(), tozala(db, 100), db.execute('SELECT COUNT(*) FROM apteka').fetchone()[0])[-1]", lv=1, files=BAZA),
    F("Tugʻilgan oylar", "`oylar(db)` — har oyda nechta oʻquvchi tugʻilgan: `{oy_raqami: soni}` (`strftime('%m', ...)` bilan, kalitlar butun son, tartibda).",
      "def oylar(db):\n    return {int(m): n for m, n in db.execute(\"SELECT strftime('%m', tugilgan) AS m, COUNT(*) FROM oquvchi GROUP BY m ORDER BY m\")}",
      "oylar(__import__('baza').yarat())", "(db := __import__('baza').yarat(), db.execute('DELETE FROM oquvchi'), oylar(db))[-1]", "(db := __import__('baza').yarat(), db.execute(\"UPDATE oquvchi SET tugilgan = '2010-03-01'\"), oylar(db))[-1]", lv=2, files=BAZA),
    F("Sotish (tranzaksiya)", "`sot(db, nom, soni)` — doʻkondan tovar sotish: miqdor yetmasa `ValueError(\"Yetarli emas\")`, tovar yoʻq boʻlsa `KeyError`; aks holda miqdorni kamaytirib (`with db:` ichida), qolgan miqdorni qaytarsin.",
      "def sot(db, nom, soni):\n    with db:\n        r = db.execute('SELECT miqdor FROM dokon WHERE nom = ?', (nom,)).fetchone()\n        if r is None:\n            raise KeyError(nom)\n        if r[0] < soni:\n            raise ValueError('Yetarli emas')\n        db.execute('UPDATE dokon SET miqdor = miqdor - ? WHERE nom = ?', (soni, nom))\n    return db.execute('SELECT miqdor FROM dokon WHERE nom = ?', (nom,)).fetchone()[0]",
      "sot(__import__('baza').yarat(), 'Non', 12)", "sot(__import__('baza').yarat(), 'Choy', 9)", "sot(__import__('baza').yarat(), 'Pishloq', 1)", "(db := __import__('baza').yarat(), sot(db, 'Sut', 5), sot(db, 'Sut', 15))[-1]", lv=3, files=BAZA),
    L("docs", "py-sqlite3"),
    L("lc", "customers-who-never-order"),
])

# ---------------------------------------------------------------- 14.13
TOPIC("am-tasodif", "Tasodif va simulyatsiya", "random bilan oʻyinlar, ehtimollar va Monte-Karlo (kitob: 14-§)", 30, r'''
## Takrorlanadigan tasodif: seed
Tasodifiy sonlar aslida **psevdotasodifiy** — maxsus algoritm bilan hisoblanadi. Bir xil boshlangʻich qiymat (`seed`) bilan doim bir xil ketma-ketlik chiqadi. Bu testlar va oʻyinlarni takrorlash uchun juda qulay:

```py
import random

g = random.Random(42)                       # oʻz generatorimiz
print([g.randint(1, 6) for _ in range(5)])
g = random.Random(42)                       # yana 42 — xuddi oʻsha sonlar
print([g.randint(1, 6) for _ in range(5)])
```

> Mashqlarda har bir funksiya `seed` oladi va `random.Random(seed)` generatoridan foydalanadi — shunda natijani tekshirish mumkin. Haqiqiy oʻyinda `seed` bermaysiz.

## Kitobdagi masalalar (14-§)
```py
import random

g = random.Random(7)
a, b = 10, 50
sonlar = [g.randint(a, b) for _ in range(5)]
print(sonlar, "→ eng kattasi", max(sonlar))         # 1-topshiriq

shashqol = g.randint(1, 6) + g.randint(1, 6)
print("Ikki tosh:", shashqol)                        # 3-topshiriq

kolodaa = [6, 7, 8, 9, 10, 2, 3, 4, 11] * 4          # 36 ta karta ochkolari
print("3 ta karta:", sum(g.sample(kolodaa, 3)))      # 4-topshiriq
```

## Monte-Karlo usuli
Koʻp marta tasodifiy tajriba oʻtkazib, natijaning **ehtimolini** yoki qiymatini taxmin qilish. Masalan, π ni "nuqta otish" bilan hisoblash:

```py
import random

g = random.Random(1)
n = 100_000
ichida = sum(1 for _ in range(n) if g.random() ** 2 + g.random() ** 2 <= 1)
print(round(4 * ichida / n, 2))
```

## Foydali funksiyalar
| Funksiya | Nima qiladi |
|---|---|
| `randint(a, b)` | `[a, b]` dan butun son (ikkala chegara kiradi) |
| `random()` | `[0, 1)` dan haqiqiy son |
| `choice(r)` | bitta element |
| `sample(r, k)` | `k` ta **takrorsiz** element |
| `choices(r, weights, k)` | `k` ta, takror bilan, vaznlar bilan |
| `shuffle(r)` | roʻyxatni joyida aralashtiradi |

!> Parol va tokenlar uchun `random` emas, `secrets` moduli (10.9-mavzu) ishlatiladi — `random` ning ketma-ketligini oldindan bilish mumkin.
''', [
    P('import random\na = random.Random(5)\nb = random.Random(5)\nprint(a.randint(1, 100) == b.randint(1, 100))', "False", "5", "Xato"),
    P('import random\ng = random.Random(1)\nr = [1, 2, 3, 4, 5]\nprint(sorted(g.sample(r, 5)) == r, len(set(g.choices(r, k=50))) <= 5)', "False True", "True False", "Xato"),
    P('import random\nr = [3, 1, 2]\nprint(random.shuffle(r))', "[1, 2, 3]", "[3, 1, 2]", "Xato",
      why="`shuffle` roʻyxatni **joyida** aralashtiradi va `None` qaytaradi."),
    Q("Nega mashqlarda `random.Random(seed)` ishlatiladi?", "Bir xil `seed` bilan natija har doim bir xil — uni tekshirish mumkin", "Tezroq ishlashi uchun", "Ancha tasodifiyroq boʻlgani uchun", "`random` moduli boshqacha ishlamaydi"),
    F("5 tadan eng kattasi", "`eng_katta(a, b, seed)` — `random.Random(seed)` bilan `[a, b]` oraliqdan 5 ta tasodifiy butun son olib, `(sonlar, eng kattasi)` qaytarsin (14-§, 1-topshiriq).",
      "import random\n\n\ndef eng_katta(a, b, seed):\n    g = random.Random(seed)\n    s = [g.randint(a, b) for _ in range(5)]\n    return s, max(s)",
      "eng_katta(10, 50, 7)", "eng_katta(1, 1, 3)", "eng_katta(-5, 5, 2026)", lv=1),
    F("Tanlab yigʻindi", "`tanlab(seed)` — 15..25 dan 10 ta tasodifiy son (`randint`), keyin ulardan 5 tasini takrorsiz tanlab (`sample`), yigʻindisini qaytarsin (14-§, 2-topshiriq).",
      "import random\n\n\ndef tanlab(seed):\n    g = random.Random(seed)\n    s = [g.randint(15, 25) for _ in range(10)]\n    return sum(g.sample(s, 5))",
      "tanlab(1)", "tanlab(42)", "75 <= tanlab(7) <= 125", lv=1),
    F("Shashqol", "`shashqol(seed, n=2)` — `n` ta shashqol toshini tashlab, `(tushgan ochkolar, yigʻindi)` qaytarsin (14-§, 3-topshiriq).",
      "import random\n\n\ndef shashqol(seed, n=2):\n    g = random.Random(seed)\n    t = [g.randint(1, 6) for _ in range(n)]\n    return t, sum(t)",
      "shashqol(3)", "shashqol(10, 5)", "shashqol(1, 0)", lv=1),
    F("Kartalar", "`karta(seed)` — 36 talik koloda: har bir masti (4 ta) uchun `6, 7, 8, 9, 10` (oʻz qiymati), valet 2, dama 3, korol 4, tuz 11 ochko. 3 ta kartani takrorsiz tanlab (`sample`), ochkolar yigʻindisini qaytarsin (14-§, 4-topshiriq).",
      "import random\n\nKOLODA = [6, 7, 8, 9, 10, 2, 3, 4, 11] * 4\n\n\ndef karta(seed):\n    return sum(random.Random(seed).sample(KOLODA, 3))",
      "karta(1)", "karta(36)", "6 <= karta(99) <= 33", lv=1),
    F("Massiv minimumi", "`massiv_min(a, b, n, seed)` — elementlari `[a, b]` dan tasodifiy olingan `n` elementli roʻyxatning eng kichigi; `n = 0` boʻlsa `None` (14-§, 5-topshiriq).",
      "import random\n\n\ndef massiv_min(a, b, n, seed):\n    g = random.Random(seed)\n    s = [g.randint(a, b) for _ in range(n)]\n    return min(s) if s else None",
      "massiv_min(1, 100, 10, 5)", "massiv_min(1, 100, 0, 5)", "massiv_min(50, 50, 3, 1)", lv=1),
    F("Parol generatori", "`parol(n, seed)` — kichik va katta lotin harflari hamda raqamlardan iborat `n` uzunlikdagi parol (`choice` bilan). Faqat mashq uchun — haqiqiy parol uchun `secrets` ishlating!",
      "import random\nimport string\n\n\ndef parol(n, seed):\n    g = random.Random(seed)\n    return ''.join(g.choice(string.ascii_letters + string.digits) for _ in range(n))",
      "parol(8, 1)", "len(parol(20, 2))", "parol(0, 3)", lv=1),
    F("Monte-Karlo π", "`pi_mk(n, seed)` — `n` ta tasodifiy nuqta bilan π ning taxminiy qiymati (darsdagidek), 2 xona.",
      "import random\n\n\ndef pi_mk(n, seed):\n    g = random.Random(seed)\n    k = sum(1 for _ in range(n) if g.random() ** 2 + g.random() ** 2 <= 1)\n    return round(4 * k / n, 2)",
      "pi_mk(1000, 1)", "pi_mk(100000, 7)", "abs(pi_mk(50000, 3) - 3.14) < 0.05", lv=2),
    F("Eng uzun seriya", "`seriya(n, seed)` — tangani `n` marta tashlang (`choice(\"GR\")`; G — gerb, R — raqam) va natija satri hamda bir xil tomonning eng uzun ketma-ket seriyasi uzunligini `(satr, uzunlik)` qilib qaytaring.",
      "import random\nfrom itertools import groupby\n\n\ndef seriya(n, seed):\n    g = random.Random(seed)\n    s = ''.join(g.choice('GR') for _ in range(n))\n    return s, max((len(list(x)) for _, x in groupby(s)), default=0)",
      "seriya(20, 1)", "seriya(0, 1)", "seriya(100, 42)[1]", lv=2),
    F("Aralashtirish", "`aralash(royxat, seed)` — roʻyxatning aralashtirilgan **nusxasini** qaytarsin (asl roʻyxat oʻzgarmasin).",
      "import random\n\n\ndef aralash(royxat, seed):\n    r = royxat[:]\n    random.Random(seed).shuffle(r)\n    return r",
      "aralash(list(range(10)), 1)", "(a := [1, 2, 3], aralash(a, 5), a)[-1]", "sorted(aralash(list('salom'), 9)) == sorted('salom')", lv=1),
    F("Lotereya", "`lotereya(seed)` — 1..49 dan 6 ta **takrorsiz** son, oʻsish tartibida.",
      "import random\n\n\ndef lotereya(seed):\n    return sorted(random.Random(seed).sample(range(1, 50), 6))",
      "lotereya(1)", "lotereya(2026)", "len(set(lotereya(7)))", lv=1),
    F("Tasodifiy yurish", "`yurish(n, seed)` — nuqta 0 dan boshlab har qadamda tasodifan `+1` yoki `−1` ga siljiydi (`choice((-1, 1))`). `(oxirgi oʻrin, eng uzoq masofa 0 dan)` qaytarsin.",
      "import random\n\n\ndef yurish(n, seed):\n    g = random.Random(seed)\n    x = m = 0\n    for _ in range(n):\n        x += g.choice((-1, 1))\n        m = max(m, abs(x))\n    return x, m",
      "yurish(10, 1)", "yurish(0, 1)", "yurish(1000, 42)", lv=2),
    F("Shashqol statistikasi", "`statistika(n, seed)` — ikki tosh `n` marta tashlanganda har bir yigʻindi (2..12) necha marta tushgani lugʻati (faqat tushganlari, kalitlar tartibda).",
      "import random\n\n\ndef statistika(n, seed):\n    g = random.Random(seed)\n    d = {}\n    for _ in range(n):\n        s = g.randint(1, 6) + g.randint(1, 6)\n        d[s] = d.get(s, 0) + 1\n    return dict(sorted(d.items()))",
      "statistika(20, 1)", "max(statistika(6000, 5).items(), key=lambda kv: kv[1])[0]", "statistika(0, 1)", lv=2),
    F("Vaznli tanlov", "`ob_havo(kunlar, seed)` — har kun uchun `choices` bilan ob-havo: `\"quyosh\"` (vazn 6), `\"bulut\"` (3), `\"yomgʻir\"` (1). Natija — har birining soni lugʻati (uchala kalit ham boʻlsin).",
      "import random\n\n\ndef ob_havo(kunlar, seed):\n    t = random.Random(seed).choices(['quyosh', 'bulut', 'yomgʻir'], weights=[6, 3, 1], k=kunlar)\n    return {k: t.count(k) for k in ['quyosh', 'bulut', 'yomgʻir']}",
      "ob_havo(30, 1)", "ob_havo(0, 1)", "sum(ob_havo(365, 2026).values())", lv=1),
    F("Tugʻilgan kun paradoksi", "`paradoks(n, sinov, seed)` — `n` kishilik guruhda kamida ikki kishining tugʻilgan kuni (1..365) bir xil boʻlish ehtimolini `sinov` ta tajriba bilan baholang, 2 xona.",
      "import random\n\n\ndef paradoks(n, sinov, seed):\n    g = random.Random(seed)\n    k = sum(1 for _ in range(sinov) if len({g.randint(1, 365) for _ in range(n)}) < n)\n    return round(k / sinov, 2)",
      "paradoks(23, 2000, 1)", "paradoks(2, 1000, 1)", "paradoks(60, 500, 3)", lv=3),
    L("lc", "shuffle-an-array"),
    L("lc", "random-pick-index"),
])
