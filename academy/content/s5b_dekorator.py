from dsl import TOPIC, P, Q, F, PR, L

# Appended to section 5 (Funksiyalar) — based on M. Aripov, N. Otahanov "Python dasturlash tili", 7.5.
# New topics are only ever appended at the end of a section so saved progress ids stay valid.

# ---------------------------------------------------------------- 5.11
TOPIC("dekoratorlar", "Dekoratorlar", "Funksiyani oʻzgartirmasdan uning imkoniyatini kengaytirish", 25, r'''
Pythonda **funksiya ham obyekt**. Uni oʻzgaruvchiga berish, boshqa funksiyaga argument qilib uzatish va funksiyadan qaytarish mumkin. Bunday obyektlar **birinchi toifali** (first-class) deyiladi.

```py
def salom():
    return "Salom!"


print(type(salom).__name__)   # function — funksiya ham obyekt
s = salom                     # oʻzgaruvchiga berish
print(s())


def ikki_marta(f):            # funksiyani argument qilib olish
    return f() + " " + f()


print(ikki_marta(salom))
```

Funksiyani qabul qiladigan yoki qaytaradigan funksiyalar **yuqori tartibli** funksiyalar deyiladi (`map`, `filter`, `sorted(key=...)` — shular jumlasidan).

## Dekorator nima?
**Dekorator** — boshqa funksiyani "oʻrab oladigan" funksiya: asl kodga tegmasdan, uning oldidan yoki keyin qoʻshimcha ish bajaradi.

```py
def dekorator(func):
    def wrapper():
        print("▶ Boshlandi")
        func()
        print("■ Tugadi")
    return wrapper


@dekorator                    # bu: salomlash = dekorator(salomlash)
def salomlash():
    print("Salom, dunyo!")


salomlash()
```

> `@dekorator` yozuvi — shunchaki qisqartma: `salomlash = dekorator(salomlash)`. Dekorator funksiya **eʼlon qilinganda** bir marta ishlaydi va uning oʻrniga `wrapper` ni qoʻyadi.

## Argumentli funksiyalar: *args, **kwargs
Dekorator har qanday funksiyaga mos boʻlishi uchun `wrapper` barcha argumentlarni qabul qilib, aslini ularga uzatadi va natijani **qaytaradi**:

```py
import functools


def jurnal(func):
    @functools.wraps(func)            # asl nom va docstring saqlanadi
    def wrapper(*args, **kwargs):
        natija = func(*args, **kwargs)
        print(f"{func.__name__}{args} → {natija}")
        return natija
    return wrapper


@jurnal
def yuza(a, b):
    """Toʻgʻri toʻrtburchak yuzi."""
    return a * b


yuza(3, 4)
yuza(5, b=2)
print(yuza.__name__, "—", yuza.__doc__)
```

!> `functools.wraps` siz `yuza.__name__` — `"wrapper"` boʻlib qoladi. Xato xabarlari va hujjatlar chalkashadi. Har doim `@functools.wraps(func)` qoʻying.

## Amaliy dekoratorlar
**1. Vaqtni oʻlchash** — funksiya qancha ishlaganini bilish:

```py
import functools
import time


def vaqt(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t = time.perf_counter()
        natija = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - t:.4f} s")
        return natija
    return wrapper


@vaqt
def yigindi(n):
    return sum(range(n))


print(yigindi(100_000) > 0)
```

**2. Xotira (keshlash)** — bir xil argument bilan qayta hisoblamaslik. Rekursiv Fibonachchi bir zumda ishlaydi:

```py
import functools


@functools.lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(80))
print(fib.cache_info().hits > 0)
```

**3. Parametrli dekorator** — dekoratorni yasaydigan funksiya (uch qavat):

```py
import functools


def takrorla(n):
    def dekorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(n)]
        return wrapper
    return dekorator


@takrorla(3)
def tanga():
    return "🪙"


print(tanga())
```

## Bir nechta dekorator
Pastdagisi birinchi qoʻllanadi (funksiyaga eng yaqini):

```py
def qalin(f):
    return lambda: "<b>" + f() + "</b>"


def qiya(f):
    return lambda: "<i>" + f() + "</i>"


@qalin
@qiya
def matn():
    return "Python"


print(matn())       # qalin(qiya(matn))
```

## Esda tuting
| Vazifa | Dekorator |
|---|---|
| keshlash | `@functools.lru_cache`, `@functools.cache` |
| sinf metodlari | `@staticmethod`, `@classmethod`, `@property` |
| data class | `@dataclass` |
| Django'da kirishni talab qilish | `@login_required` |
''', [
    P('def f():\n    return 5\n\n\ng = f\nprint(g() + f())', "5", "ff", "Xato"),
    P('def d(func):\n    def w():\n        return func() * 2\n    return w\n\n\n@d\ndef son():\n    return 21\n\n\nprint(son())', "21", "2121", "None"),
    P('def d(func):\n    print("dekorator ishladi")\n    return func\n\n\n@d\ndef f():\n    return "f"\n\n\nprint("oxiri")', "oxiri", "f\noxiri", "dekorator ishladi\nf\noxiri",
      why="Dekorator funksiya **eʼlon qilinayotganda** ishlaydi — `f()` chaqirilmasa ham. Shuning uchun avval `dekorator ishladi` chiqadi."),
    P('def d(func):\n    def wrapper():\n        return func()\n    return wrapper\n\n\n@d\ndef salom():\n    return 1\n\n\nprint(salom.__name__)', "salom", "d", "func",
      why="`wrapper` asl funksiya oʻrnini egalladi. Nomni saqlash uchun `@functools.wraps(func)` kerak."),
    P('def qavs(f):\n    return lambda: "(" + f() + ")"\n\n\ndef yulduz(f):\n    return lambda: "*" + f() + "*"\n\n\n@qavs\n@yulduz\ndef x():\n    return "x"\n\n\nprint(x())', "*(x)*", "(x)", "*x*"),
    P('def hisob():\n    n = 0\n    def ichki():\n        nonlocal n\n        n += 1\n        return n\n    return ichki\n\n\nc = hisob()\nc()\nc()\nprint(c())', "1", "0", "Xato"),
    P('def kopaytir(k):\n    def d(func):\n        return lambda x: func(x) * k\n    return d\n\n\n@kopaytir(10)\ndef ikki(x):\n    return x + 2\n\n\nprint(ikki(3))', "32", "30", "Xato", lv=2),
    Q("`@dekorator` yozuvi aslida nimaga teng?", "`f = dekorator(f)`", "`dekorator = f(dekorator)`", "`f()` ni ikki marta chaqirishga", "`import dekorator`"),
    Q("Nega `wrapper(*args, **kwargs)` deb yoziladi?", "Har qanday argumentli funksiyani oʻrab, argumentlarni aslicha uzatish uchun", "Tezroq ishlashi uchun", "Funksiya nomini saqlash uchun", "Bu majburiy sintaksis"),
    F("Natijani kvadratga", "`kvadrat(func)` dekoratori — funksiya natijasini kvadratga koʻtarib qaytarsin (argumentlar istalgancha boʻlishi mumkin).",
      "def kvadrat(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs) ** 2\n    return wrapper",
      "kvadrat(lambda x: x + 1)(3)", "kvadrat(lambda a, b: a - b)(2, 7)", "kvadrat(abs)(-4)", lv=1),
    F("Jurnal satri", "`jurnal(func)` dekoratori — natijani emas, `\"NOM(argumentlar) = natija\"` satrini qaytarsin. Argumentlar `repr` bilan, vergul va boʻsh joy bilan ajratilsin (masalan, `max(3, 7) = 7`).",
      "def jurnal(func):\n    def wrapper(*args):\n        a = ', '.join(repr(x) for x in args)\n        return f'{func.__name__}({a}) = {func(*args)}'\n    return wrapper",
      "jurnal(max)(3, 7)", "jurnal(len)('salom')", "jurnal(abs)(-2)", lv=1),
    F("Chaqiruvlar soni", "`hisoblagich(func)` dekoratori — har chaqiruvda `wrapper.soni` ni 1 ga oshirsin (boshida 0) va asl natijani qaytarsin.",
      "def hisoblagich(func):\n    def wrapper(*args, **kwargs):\n        wrapper.soni += 1\n        return func(*args, **kwargs)\n    wrapper.soni = 0\n    return wrapper",
      "(f := hisoblagich(abs), f(-1), f(2), f(-3), f.soni)[-1]", "hisoblagich(len).soni", "(g := hisoblagich(str.upper), g('a'))[-1]", lv=2),
    F("Oddiy kesh", "`xotira(func)` dekoratori — bir xil argumentlar (`args`) bilan qayta chaqirilganda funksiyani ishlatmasdan saqlangan natijani qaytarsin (lugʻat bilan).",
      "def xotira(func):\n    saqlangan = {}\n    def wrapper(*args):\n        if args not in saqlangan:\n            saqlangan[args] = func(*args)\n        return saqlangan[args]\n    return wrapper",
      "(chaq := [], g := xotira(lambda x: chaq.append(x) or x * 2), g(3), g(3), g(4), g(3), len(chaq))[-1]",
      "xotira(lambda a, b: a + b)(2, 3)", "(h := xotira(pow), h(2, 10), h(2, 10))[-1]", lv=2),
    F("Takrorlash", "`takrorla(n)` — parametrli dekorator: oʻralgan funksiyani `n` marta chaqirib, natijalar roʻyxatini qaytarsin.",
      "def takrorla(n):\n    def dekorator(func):\n        def wrapper(*args, **kwargs):\n            return [func(*args, **kwargs) for _ in range(n)]\n        return wrapper\n    return dekorator",
      "takrorla(3)(lambda: 'salom')()", "takrorla(2)(lambda x: x * x)(5)", "takrorla(0)(print)()", lv=2),
    F("Musbat argumentlar", "`musbat(func)` dekoratori — pozitsion argumentlardan birortasi manfiy boʻlsa `ValueError(\"Manfiy son: X\")` chiqarsin (X — birinchi manfiy qiymat), aks holda funksiyani bajarsin.",
      "def musbat(func):\n    def wrapper(*args, **kwargs):\n        for a in args:\n            if a < 0:\n                raise ValueError(f'Manfiy son: {a}')\n        return func(*args, **kwargs)\n    return wrapper",
      "musbat(lambda a, b: a * b)(3, 4)", "musbat(lambda a, b: a * b)(3, -4)", "musbat(lambda: 'ok')()", "musbat(pow)(2, 3)"),
    F("Nomni saqlash", "`saqla(func)` dekoratori `functools.wraps` bilan yozilsin: natijani `str` ga aylantirib qaytarsin, lekin `__name__` va `__doc__` asl funksiyaniki qolsin.",
      "import functools\n\n\ndef saqla(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        return str(func(*args, **kwargs))\n    return wrapper",
      "saqla(len).__name__", "saqla(len)([1, 2, 3])", "(lambda f: f.__doc__)(saqla(abs)) == abs.__doc__", "saqla(sum).__name__"),
    F("Ruxsat tekshiruvi", "`ruxsat(rol)` — parametrli dekorator: oʻralgan funksiyaning birinchi argumenti — foydalanuvchi lugʻati. Uning `\"rol\"` kaliti `rol` ga teng boʻlmasa `PermissionError(\"Ruxsat yoʻq\")`, teng boʻlsa funksiya natijasi qaytsin (Django'dagi `@login_required` gʻoyasi).",
      "def ruxsat(rol):\n    def dekorator(func):\n        def wrapper(user, *args, **kwargs):\n            if user.get('rol') != rol:\n                raise PermissionError('Ruxsat yoʻq')\n            return func(user, *args, **kwargs)\n        return wrapper\n    return dekorator",
      "ruxsat('admin')(lambda u: 'Panel: ' + u['ism'])({'ism': 'Ali', 'rol': 'admin'})", "ruxsat('admin')(lambda u: 'Panel')({'ism': 'Vali', 'rol': 'oquvchi'})", "ruxsat('ustoz')(lambda u, n: n * 2)({'rol': 'ustoz'}, 21)", "ruxsat('admin')(lambda u: 1)({})", lv=3),
    L("docs", "py-functools"),
    L("docs", "py-functional", title="Functional Programming HOWTO — yuqori tartibli funksiyalar"),
    L("lc", "fibonacci-number", note="Rekursiv yeching va `@functools.lru_cache` qoʻshib tezlikni solishtiring."),
])
