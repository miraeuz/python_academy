from dsl import TOPIC, P, Q, F, PR, L

# Appended to section 8 (OOP) — book §18.5 (aralashmalar), §18.9 (__slots__), §18.11 (sinf dekoratorlari).

# ---------------------------------------------------------------- 8.13
TOPIC("slots-mixin", "Mixinlar, __slots__ va sinf dekoratorlari", "Sinflarga imkoniyat qoʻshish va atributlarni cheklash", 25, r'''
Bu mavzu OOP ning uchta amaliy vositasini koʻrsatadi: **mixin** (aralashma) sinflar, atributlarni cheklovchi `__slots__` va **sinf dekoratorlari**.

## 1. Mixin — "qoʻshimcha imkoniyat" sinfi
**Mixin** — oʻzi alohida ishlatilmaydigan, faqat boshqa sinflarga bitta-ikkita metod "aralashtirib" beradigan kichik sinf. Koʻp vorislik orqali qoʻshiladi:

```py
import json


class JSONMixin:
    def json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)


class ReprMixin:
    def __repr__(self):
        maydonlar = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{type(self).__name__}({maydonlar})"


class Talaba(JSONMixin, ReprMixin):
    def __init__(self, ism, ball):
        self.ism, self.ball = ism, ball


t = Talaba("Oʻktam", 92)
print(t)
print(t.json())
print([k.__name__ for k in Talaba.__mro__])
```

> Mixin nomi odatda `...Mixin` bilan tugaydi va `__init__` yozmaydi. Django'da `LoginRequiredMixin`, `JSONResponseMixin` kabi mixinlar juda koʻp.

## 2. __slots__ — faqat ruxsat etilgan atributlar
Odatda obyekt atributlari `__dict__` lugʻatida saqlanadi — istalgan yangi atribut qoʻshish mumkin (va xato yozilgan nom ham "jim" qoʻshilib ketadi). `__slots__` atributlar roʻyxatini **qotiradi**:

```py
class Nuqta:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


n = Nuqta(3, 4)
n.x = 10                      # ruxsat etilgan
try:
    n.z = 5                   # roʻyxatda yoʻq
except AttributeError as e:
    print("AttributeError:", e)
print(hasattr(n, "__dict__"))  # __dict__ yoʻq — xotira tejaladi
```

| Oddiy sinf | `__slots__` li sinf |
|---|---|
| istalgan atribut qoʻshiladi | faqat roʻyxatdagilar |
| `__dict__` bor | `__dict__` yoʻq → kam xotira |
| millionlab obyektda sekinroq | tezroq va ixcham |

## 3. Sinf dekoratorlari
Dekorator funksiyalarga qanday ishlasa (5.11-mavzu), sinflarga ham shunday: sinfni qabul qiladi, uni oʻzgartiradi (yoki roʻyxatga oladi) va qaytaradi.

```py
REESTR = {}


def royxatga_ol(cls):
    REESTR[cls.__name__] = cls      # sinfni "katalogga" yozib qoʻyamiz
    return cls


def chiroyli_str(cls):
    def __str__(self):
        return f"<{cls.__name__}: {', '.join(map(str, vars(self).values()))}>"
    cls.__str__ = __str__           # sinfga yangi metod qoʻshamiz
    return cls


@royxatga_ol
@chiroyli_str
class Kitob:
    def __init__(self, nom, muallif):
        self.nom, self.muallif = nom, muallif


print(REESTR)
print(Kitob("Oʻtkan kunlar", "A. Qodiriy"))
```

> Siz allaqachon sinf dekoratorini ishlatgansiz: `@dataclass` (8.11-mavzu) aynan shunday — sinfga `__init__`, `__repr__`, `__eq__` ni avtomatik qoʻshadi.

## 4. __del__ — obyekt oʻchirilganda
Kitobdagi 18.3-boʻlimda `__init__` bilan birga `__del__` ham bor: u obyekt xotiradan oʻchirilayotganda chaqiriladi.

```py
class Ulanish:
    def __init__(self, nom):
        self.nom = nom
        print(self.nom, "ochildi")

    def __del__(self):
        print(self.nom, "yopildi")


u = Ulanish("baza")
del u
print("dastur davom etyapti")
```

!> `__del__` qachon chaqirilishiga tayanmang — resurslarni yopish uchun `with` (7.5-mavzu) ishonchliroq.
''', [
    P('class A:\n    __slots__ = ("x",)\n\n\na = A()\na.x = 1\ntry:\n    a.y = 2\nexcept AttributeError:\n    print("yoʻq")\nelse:\n    print("bor")', "bor", "1", "Xato"),
    P('class M:\n    def salom(self):\n        return "M"\n\n\nclass B:\n    def salom(self):\n        return "B"\n\n\nclass C(M, B):\n    pass\n\n\nprint(C().salom())', "B", "MB", "Xato"),
    P('def qosh(cls):\n    cls.x = 42\n    return cls\n\n\n@qosh\nclass K:\n    pass\n\n\nprint(K.x)', "None", "Xato", "K"),
    P('class N:\n    __slots__ = ("a", "b")\n\n\nprint(len(N.__slots__), hasattr(N(), "__dict__"))', "2 True", "1 False", "Xato"),
    P('class SalomMixin:\n    def salom(self):\n        return "Salom, " + type(self).__name__\n\n\nclass Robot(SalomMixin):\n    pass\n\n\nprint(Robot().salom())', "Salom, SalomMixin", "Salom, self", "Xato"),
    P('R = []\n\n\ndef reg(cls):\n    R.append(cls.__name__)\n    return cls\n\n\n@reg\nclass A:\n    pass\n\n\n@reg\nclass B:\n    pass\n\n\nprint(R)', "[]", "['A']", "['reg', 'reg']"),
    P('def bekor(cls):\n    return None\n\n\n@bekor\nclass X:\n    pass\n\n\nprint(X)', "<class 'X'>", "X", "Xato", lv=2,
      why="Sinf dekoratori nima qaytarsa, sinf nomi shunga bogʻlanadi. `cls` ni qaytarishni unutmang!"),
    Q("Mixin sinf nima?", "Boshqa sinflarga koʻp vorislik orqali qoʻshimcha metod beradigan kichik yordamchi sinf", "Abstrakt sinfning boshqa nomi", "Ichki (nested) sinf", "Faqat atributlardan iborat sinf"),
    Q("`__slots__` ning asosiy foydasi?", "Atributlar roʻyxatini cheklaydi va xotirani tejaydi (`__dict__` yaratilmaydi)", "Sinfni abstrakt qiladi", "Metodlarni tezlashtiradi", "Vorislikni taqiqlaydi"),
    F("Qotirilgan nuqta", "`Nuqta(x, y)` sinfi `__slots__ = (\"x\", \"y\")` bilan yozilsin va `masofa()` metodi koordinata boshidan masofani (2 xona) qaytarsin. Boshqa atribut qoʻshishga urinish `AttributeError` bersin.",
      "class Nuqta:\n    __slots__ = ('x', 'y')\n\n    def __init__(self, x, y):\n        self.x, self.y = x, y\n\n    def masofa(self):\n        return round((self.x ** 2 + self.y ** 2) ** 0.5, 2)",
      "Nuqta(3, 4).masofa()", "hasattr(Nuqta(0, 0), '__dict__')", "(n := Nuqta(1, 2), setattr(n, 'z', 3))", "Nuqta(1, 1).masofa()", lv=1),
    F("Repr mixin", "`ReprMixin` — `__repr__` ni `SinfNomi(k=v, ...)` koʻrinishida qaytarsin (`v` — `repr`, `__dict__` tartibida). `Mahsulot(nom, narx)` uni meros qilib olsin.",
      "class ReprMixin:\n    def __repr__(self):\n        m = ', '.join(f'{k}={v!r}' for k, v in self.__dict__.items())\n        return f'{type(self).__name__}({m})'\n\n\nclass Mahsulot(ReprMixin):\n    def __init__(self, nom, narx):\n        self.nom, self.narx = nom, narx",
      "repr(Mahsulot('Non', 4000))", "repr([Mahsulot('A', 1)])", "issubclass(Mahsulot, ReprMixin)", lv=1),
    F("Taqqoslash mixini", "`TaqqosMixin` — `kalit()` metodiga tayanib `__eq__` va `__lt__` ni bersin. `Talaba(ism, ball)` mixinni meros oladi, `kalit()` — ball. Natijada talabalarni `sorted` va `max` bilan ishlatish mumkin boʻlsin.",
      "class TaqqosMixin:\n    def __eq__(self, other):\n        return self.kalit() == other.kalit()\n\n    def __lt__(self, other):\n        return self.kalit() < other.kalit()\n\n\nclass Talaba(TaqqosMixin):\n    def __init__(self, ism, ball):\n        self.ism, self.ball = ism, ball\n\n    def kalit(self):\n        return self.ball",
      "[t.ism for t in sorted([Talaba('Ali', 80), Talaba('Vali', 95), Talaba('Gul', 70)])]", "max([Talaba('A', 5), Talaba('B', 9)]).ism", "Talaba('X', 50) == Talaba('Y', 50)", lv=2),
    F("Sinflar reestri", "`REESTR` lugʻati va `royxatga_ol(cls)` sinf dekoratori: sinfni `REESTR[nomi]` ga yozib, sinfning oʻzini qaytarsin. `yarat(nom, *args)` — reestrdagi sinfdan obyekt yaratsin (yoʻq boʻlsa `KeyError`).",
      "REESTR = {}\n\n\ndef royxatga_ol(cls):\n    REESTR[cls.__name__] = cls\n    return cls\n\n\ndef yarat(nom, *args):\n    return REESTR[nom](*args)",
      "(royxatga_ol(type('Mushuk', (), {})), 'Mushuk' in REESTR)[-1]", "(royxatga_ol(int), yarat('int', '42'))[-1]", "yarat('YoqSinf')", "royxatga_ol(str) is str", lv=2),
    F("Avtomatik __str__", "`chiroyli(cls)` sinf dekoratori sinfga `__str__` qoʻshsin: `\"<SinfNomi: qiymat1, qiymat2>\"` (`vars(self)` qiymatlari tartibida).",
      "def chiroyli(cls):\n    def __str__(self):\n        return f\"<{cls.__name__}: {', '.join(map(str, vars(self).values()))}>\"\n    cls.__str__ = __str__\n    return cls",
      "(K := chiroyli(type('Kitob', (), {'__init__': lambda s, a, b: s.__dict__.update(nom=a, yil=b)})), str(K('Sarob', 1937)))[-1]",
      "(B := chiroyli(type('Bosh', (), {})), str(B()))[-1]", "chiroyli(type('Z', (), {})).__name__", lv=2),
    F("Standart qiymatlar", "`standart(**qiymatlar)` — parametrli sinf dekoratori: har bir `kalit=qiymat` ni sinf atributi qilib qoʻshsin va sinfni qaytarsin.",
      "def standart(**qiymatlar):\n    def dekorator(cls):\n        for k, v in qiymatlar.items():\n            setattr(cls, k, v)\n        return cls\n    return dekorator",
      "(S := standart(til='uz', versiya=2)(type('Sozlama', (), {})), S.til, S.versiya)[1:]", "(T := standart()(type('T', (), {})), hasattr(T, 'til'))[-1]", "(U := standart(x=1)(type('U', (), {'x': 0})), U.x)[-1]", lv=2),
    F("Yagona obyekt", "`yagona(cls)` sinf dekoratori (Singleton): sinf necha marta chaqirilmasin, faqat **birinchi** yaratilgan obyekt qaytarilsin. Dekorator funksiya qaytarsin.",
      "def yagona(cls):\n    obyekt = {}\n    def ol(*args, **kwargs):\n        if 'o' not in obyekt:\n            obyekt['o'] = cls(*args, **kwargs)\n        return obyekt['o']\n    return ol",
      "(A := yagona(type('Baza', (), {})), A() is A())[-1]", "(B := yagona(list), B([1]), B([2]))[-1]", "(C := yagona(dict), D := yagona(dict), C() is D())[-1]", lv=3),
    F("Jurnal mixini", "`JurnalMixin` — `jurnal` roʻyxati (har obyekt uchun alohida, birinchi yozishda yaratilsin) va `yoz(matn)` metodi (`\"SinfNomi: matn\"` qoʻshadi). `Hisob(balans)` mixinni oladi; `toldir(s)` balansni oshirib, `\"+s\"` ni jurnalga yozadi.",
      "class JurnalMixin:\n    def yoz(self, matn):\n        if not hasattr(self, 'jurnal'):\n            self.jurnal = []\n        self.jurnal.append(f'{type(self).__name__}: {matn}')\n\n\nclass Hisob(JurnalMixin):\n    def __init__(self, balans):\n        self.balans = balans\n\n    def toldir(self, s):\n        self.balans += s\n        self.yoz(f'+{s}')",
      "(h := Hisob(100), h.toldir(50), h.toldir(25), h.balans, h.jurnal)[3:]", "(a := Hisob(0), b := Hisob(0), a.toldir(1), hasattr(b, 'jurnal'))[-1]", "issubclass(Hisob, JurnalMixin)", lv=3),
    L("docs", "py-datamodel", title="Data model: __slots__ va maxsus metodlar"),
    L("docs", "py-classes", title="Classes: koʻp vorislik va MRO"),
    L("lc", "design-parking-system", note="Kichik sinf dizayni: `__slots__` bilan yozib koʻring."),
])
