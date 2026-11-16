# Kitoblar va qoʻshimcha nazariya — 2.3.0

Uchala kitobning mundarijasi mavjud kurs bilan solishtirildi. Asosiy kursning 143 mavzusi saqlandi. Kutubxona → Kitob darslari orqali 4 guruhdagi 12 yangi nazariy dars ochiladi. Ular asosiy kursning raqamlari, mashqlari yoki imtihonlarini oʻzgartirmaydi.

| Yangi guruh | Darslar |
|---|---|
| Dasturlashga kirish | Algoritm va modellashtirish; IDLE va faylli dastur; kiritish-chiqarish |
| Turtle grafikasi | Koordinatalar, yoʻnalish va qalam; shakllar, rang va toʻldirish |
| Tkinter interfeyslari | Oyna va hodisalar; formalar va vidjetlar; matn va jarayon indikatori; fayl tanlash va menyu |
| Maʼlumotlarni tasvirlash | Matplotlib va koordinata oʻqlari; diagrammalar; kontur va 3D sirt |

## Mundarija darajasidagi qamrov

Aripov/Otahanov kitobidagi Python asoslari, sonlar, shartlar, sikllar, satrlar, roʻyxatlar, kortejlar, lugʻatlar, toʻplamlar, funksiyalar, fayllar, istisnolar, modullar, OOP va standart kutubxona yoʻnalishlari mavjud asosiy kurs bilan qoplanadi. Yetishmagan Turtle va Tkinter yoʻnalishlari yangi guruhlarga ajratildi.

Axatov/Nazarov kitobining algoritmlash va muhit haqidagi kirish qismi yangi kirish darslari bilan toʻldirildi. Shart, takrorlash, funksiya, satr va fayllar mavjud kursda bor. Grafiklar boʻlimi Matplotlib, diagrammalar, kontur va 3D darslari bilan qoʻshildi.

Mengliyev va hammualliflar kitobidagi boshlangʻich muhit, turlar, operatorlar, shart va sikllar, funksiyalar, kolleksiyalar va satrlar mavjud kurs hamda yangi kirish darslariga mos keladi.

Bu har bir kichik API yoki kitobdagi har bir paragraf alohida darsga aylantirildi degani emas. Kitoblarning toʻliq matni Kutubxonada mavjud; ilova darslari mustaqil yozilgan tushuntirish va kod namunalaridir. Asosiy kursni boyitgan oldingi tahrirlar LESSON-REVISION.md da qayd etilgan.

## Manbalar va oflayn oʻqish

- M. M. Aripov, N. A. Otahanov: Pyton dasturlash tili (2).pdf — 296 sahifa.
- A. Axatov, F. Nazarov: PYTHON TILIDA DASTURLASH ASOSLARI (I-QISM).pdf — 181 sahifa.
- Sh. A. Mengliyev va hammualliflar: Python_dasturlash_tili[1].pdf — 158 sahifa.

Uchala berilgan PDF public/books ichida toʻliq joylashtirildi. PDF.js oʻquvchisi sahifa raqami, oldingi/keyingi sahifa, mundarija havolalari, kattalashtirish, matn koʻrinishi va oxirgi sahifani eslab qolishni qoʻllaydi. Tashqi PDF xizmatiga ulanish kerak emas.

## Aniqlashtirilgan xatolar

Turtle penup qalamni koʻtaradi, pendown tushiradi; undo argumentsiz chaqiriladi. Tkinter mainloop hodisalarni qayta ishlaydi; Combobox.get qiymat, current indeks beradi. Gistogramma ustunli kategoriyalar diagrammasidan farq qiladi; contour doiraviy diagramma emas. Grafiklar faqat musbat koordinatalar bilan cheklanmaydi.

Turtle/Tkinter mahalliy grafik Python muhitida, Matplotlib esa oʻrnatilgan paket bilan bajariladi. Ilova muharriri bu GUI misollarini bajarishga vaʼda bermaydi. Yangi kodlarning sintaksisi tekshirildi; mahalliy GUI oynalari bu muhitda ishga tushirib tekshirilmadi.

## Dizayn va tekshiruv

Asosiy sahifalarda sunʼiy maksimal kenglik cheklovlari olib tashlandi. Dars sahifasi matn va yordamchi paneldan, sozlamalar keng ekranda ikki ustundan foydalanadi. Oʻquv yoʻlining yoniga boʻlim rejasi qoʻshildi. Tor ekranda ustunlar moslashadi. Matnni haddan tashqari choʻzish oʻrniga yordamchi panellar boʻsh joydan foydalanadi.

PDF ochish, matn rejimi, sahifa boshqaruvi va eslab qolish brauzerda tekshirildi. Native Electron installer va GitHub Actions bu muhitda bajarilmadi.
