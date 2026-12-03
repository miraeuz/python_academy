# Python Academy 2.55.0 — Mirae Academy

Mavzu mashqlari endi olti formatni qo‘llaydi. Katta savol xaritasi yig‘iladigan panelga ko‘chirildi; savol, kod va javoblar uchun ko‘proq joy ajratildi. Ko‘p javobli topshiriqlar keng ekranda ikki ustunda, tor ekranda bir ustunda ko‘rsatiladi.

| Format | Savollar soni |
| --- | ---: |
| Bitta javob | 570 |
| Rost / yolg‘on | 273 |
| Natijani yozish | 374 |
| Qisqa javob | 35 |
| Bir nechta javob | 143 |
| Kod qatorlarini tartiblash | 41 |
| Jami | 1436 |

143 ta umumlashtiruvchi topshiriq va 41 ta tartiblash topshirig‘i qo‘shildi. Qolgan yangi formatlar avvalgi savollardan moslashtirildi. Umumlashtirish topshiriqlari aynan shu mavzudagi avvalgi savol va kodlarni mustahkamlaydi. Har bir mavzuga barcha formatlar sun’iy ravishda kiritilmadi: tartiblash uchun faqat tekshiriladigan, o‘tilgan kod tanlandi.

## Ishlash tartibi

- Tanlash javobni darhol topshirmaydi. O‘quvchi «Tekshirish» yoki Ctrl/⌘ + Enter bilan tasdiqlaydi.
- Ko‘p javobli savolda barcha to‘g‘ri javoblar va faqat ular tanlanishi shart.
- Natija yozishda harf registri, bo‘sh joylar va bo‘sh qatorlar hisobga olinadi. Windows/macOS/Linux qator yakunlari moslashtiriladi; oxirgi yakunlovchi yangi qator ixtiyoriy.
- Tartiblashda ↑/↓ tugmalari sichqoncha, sensor ekran va klaviatura bilan ishlaydi. Bir xil to‘g‘ri natija beradigan barcha tekshirilgan tartiblar qabul qilinadi.
- Javoblar mahalliy saqlanadi. Sahifa qayta ochilganda oxirgi mavzu va mashq tiklanadi. Buzilgan javob qoralamasi sahifani ishdan chiqarmaydi.
- «Qayta mashq» mavjud. Bir mashqni takroran yechish qo‘shimcha XP bermaydi.
- Avvalgi mashq identifikatorlari va indekslari saqlangan; o‘quvchining mavjud natijalari ko‘chirilmaydi yoki o‘chirilmaydi.
- Mavzu ichidagi ko‘rsatish tartibi: oson savollar → yozma javob → umumlashtirish va tartiblash → kod yozish → tashqi masalalar. Bir tur ichida murakkablik hisobga olinadi.

## Tekshirish va yig‘ish

`academy/` ichida:

```sh
npm ci
npm run content
npm run test:quiz
npm run check
npm run build
```

Brauzer regressiya sinovi uchun Playwright 1.62.1 va Chromium kerak:

```sh
npm install --no-save --package-lock=false playwright@1.62.1
npx playwright install chromium
node tests/quiz-ui.cjs
```

`TEST_REPORT-2.55.0.md` va `verification/2.55.0/` tekshiruv natijalarini saqlaydi. GitHub Actions orqali desktop ilovani yig‘ish uchun mavjud `build-academy.yml` ishlatiladi.

Bu yangilanish `academy/` dagi Svelte/Electron ilovasiga tegishli. Arxivdagi eski Flutter ilovasi bu bosqichda qayta ishlanmadi. Bo‘lim imtihonlari qaytarilmadi. Hech narsa nashr qilinmadi; ZIP — yig‘ish uchun manba kod, tayyor APK/IPA/EXE emas.
