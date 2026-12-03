# Python Academy — maxfiylik haqida

Mirae Academy · 2.55.0 · yangilangan: 2026-yil 29-noyabr.
Bu matn `academy/` ichidagi ishstol ilovasiga tegishli. Repozitoriydagi eski ICPC/Flutter ilovalari uchun tavsif emas.

## Oʻqish maʼlumotlari

Ism, mavzu va mashq natijalari, XP, kod va savol qoralamalari, qaydlar va
sozlamalar shu kompyuterning ilova maʼlumotlar papkasida saqlanadi.
Asosiy kalit: `mirae-academy:v1`. Kitob sahifasi va PDF masshtabi alohida
`mirae-book:<kitob-id>` kalitlarida saqlanadi. Avtomatik analitika yoki
xatolik hisobotini yuboruvchi xizmat bu versiyada yoʻq.

Dars kodi Pyodide orqali mahalliy ishchi jarayonda bajariladi. Ilova oʻzi kod,
qaydlar yoki natijalarni hech qaysi serverga yubormaydi. Biroq foydalanuvchi yozgan Python kodi brauzerning tarmoq imkoniyatlarini
chaqirishi mumkin; «hech qanday kod internetga chiqa olmaydi» degan kafolat yoʻq.
Tashqi masala havolalari brauzerda ochiladi va u saytlarning qoidalari amal qiladi.

## Faollashtirish va serverlar

Bu versiyada faollashtirish, litsenziya kodi, Telegram boti yoki boshqa server
bilan aloqa yoʻq. Ilova ismni faqat shu kompyuterda saqlaydi va hech qayerga yubormaydi.

## Zaxira, tozalash va oʻchirish

Sozlamalardagi JSON zaxira asosiy oʻqish holatini, jumladan qaydlarni oʻz ichiga
oladi. **Kitob oʻqish joylari, PDF masshtabi va oyna holati unga kirmaydi.** Zaxira faylini boshqalarga bersangiz, uning ichidagi maʼlumotlar
ham ularga oʻtadi.

«Natijalarni tozalash» ism, mavzu/rang sozlamasi, interfeys masshtabi, qaydlar va
yon panel holatini saqlab qoladi. Kitob holatini oʻchirmaydi.
Windows oʻchirgichi ham bu versiyada foydalanuvchi maʼlumotini avtomatik oʻchirmaydi.

Barcha mahalliy maʼlumotni oʻchirish uchun kerakli zaxirani oling, ilovani yoping
va Electron `appData` papkasidagi `Mirae-Academy` katalogini oʻchiring. Windowsda
odatda `%APPDATA%\Mirae-Academy`, macOSda `~/Library/Application Support/Mirae-Academy`,
Linuxda `$XDG_CONFIG_HOME/Mirae-Academy` yoki `~/.config/Mirae-Academy`.
Bu qaytarib boʻlmaydigan mahalliy oʻchirish.

Qoʻshimcha mahalliy fayllar: `window-state.json` (oyna holati), Electron keshi.

## English summary

This notice covers the Academy desktop code in this package. Learning data stays
local unless the learner exports it or writes code that makes network requests.
There is no activation, licence server or Telegram integration in this version:
the app sends no data to any server. JSON backup excludes book positions, PDF zoom
and window state. Progress reset and uninstall do not erase all local data.
