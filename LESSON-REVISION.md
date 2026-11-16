# Dars matnlari tahriri — 2.2

Created by MIRAE ACADEMY.

## Qamrov

Bu versiyada faqat dars mazmuni tahrirlandi. Mavzu identifikatorlari, ularning tartibi, mashqlar, qoʻshimcha masalalar va testlar saqlandi. 2–10-boʻlimlarga oʻquv yoʻnalishi kiritildi. 23 mavzuga tushuntirishlar qoʻshildi, 22 yangi bajariladigan dars namunasi kiritildi. Mavjud 695 namuna bilan jami 717 dars kodi. Dars namunalari baholanadigan mashq emas.

## Ishlatilgan manbalar va oʻqilgan qismlar

- M. M. Aripov, N. A. Otahanov, **Pyton dasturlash tili (2).pdf**, 296 PDF sahifa. Koʻrilgan qismlar: 1–5, 18–21, 38–46, 88–93, 291–296. Sonli aniqlik, roʻyxat nusxasi, matritsa, fayl rejimlari va mundarija bo‘yicha qamrov solishtirildi.
- A. Axatov, F. Nazarov, **PYTHON TILIDA DASTURLASH ASOSLARI (I-QISM).pdf**, 181 PDF sahifa, 2020. Koʻrilgan qismlar: 1–6, 8–12, 23–39, 83–89. Algoritmlash, interaktiv/faylli bajarish, kiritish-chiqarish va funksiyalar izohlari solishtirildi.
- Sh. A. Mengliyev va hammualliflar, **Python_dasturlash_tili[1].pdf**, 158 PDF sahifa, 2021. Koʻrilgan qismlar: 1–6, 142–158. Satrlar va mundarija solishtirildi.

Sahifa raqamlari PDF sahifalaridir. Uchala kitobning har bir sahifasi toʻliq audit qilindi degan daʼvo yoʻq. Matnlar kitoblardan uzun koʻchirma emas: ilova uchun yangidan yozilgan pedagogik izohlar va mustaqil namunalar. 2.2 versiyasida kitoblarning oʻzi ZIPga kiritilmagan edi. 2.3 versiyasida uchala PDF Kutubxonaga qoʻshildi; BOOK-COVERAGE.md ga qarang.

## Muhim aniqlashtirishlar

- find() topilmaganda -1; mavjudlik uchun in ishlatiladi.
- strlen/strcmp/strrev Python ichki funksiyalari emas; len, taqqoslash operatorlari va kesish ishlatiladi.
- str Unicode matn; ord faqat ASCII bilan cheklanmaydi. Belgilar va UTF-8 baytlari soni farqlanadi.
- int nol tomonga, // va floor pastga yoʻnaladi; manfiy misollar berildi.
- math.gcd va math.dist nomlari aniqlashtirildi; isclose, isfinite va NaN maʼnosi ajratildi.
- Roʻyxatning taxallusi, yuzaki nusxa va matritsa satrlarining mustaqilligi tushuntirildi.
- w mavjud faylni tozalashi, a oxiriga yozishi, with faylni yopishi aniq yozildi.
- Funksiya ajratish avtomatik tezlashish emas; return/print/None farqi bayon qilindi.

## Tuzilma

`academy/content/lesson_revision.py` — qayta yigʻishda saqlanadigan tahrirlar. `content/build.py` ularni dars bloklariga qoʻshib, kodlarni ishga tushirib tekshiradi. Boshlangʻich sintaksisdagi “har qator bitta buyruq” umumlashtirishi asl manba faylida tuzatildi.

Keyingi bosqichlar: avval mavzularga mos amaliy mashqlar va masalalar; undan keyin testlar. Bu versiyada ularning tarkibi oʻzgartirilmadi.
