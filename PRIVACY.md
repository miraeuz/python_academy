# Python Academy — maxfiylik haqida

Mirae Academy · 2.55.0 · yangilangan: 2026-yil 29-noyabr.
Bu matn `academy/` ichidagi ishstol ilovasi va `academy/license-server/`
xizmatiga tegishli. Repozitoriydagi eski ICPC/Flutter ilovalari uchun tavsif emas.

## Oʻqish maʼlumotlari

Ism, mavzu va mashq natijalari, XP, kod va savol qoralamalari, qaydlar va
sozlamalar shu kompyuterning ilova maʼlumotlar papkasida saqlanadi.
Asosiy kalit: `mirae-academy:v1`. Kitob sahifasi va PDF masshtabi alohida
`mirae-book:<kitob-id>` kalitlarida saqlanadi. Avtomatik analitika yoki
xatolik hisobotini yuboruvchi xizmat bu versiyada yoʻq.

Dars kodi Pyodide orqali mahalliy ishchi jarayonda bajariladi. Ilova odatiy
faollashtirish soʻrovlariga kod, qaydlar yoki natijalarni qoʻshmaydi.
Biroq foydalanuvchi yozgan Python kodi brauzerning tarmoq imkoniyatlarini
chaqirishi mumkin; «hech qanday kod internetga chiqa olmaydi» degan kafolat yoʻq.
Tashqi masala havolalari brauzerda ochiladi va u saytlarning qoidalari amal qiladi.

## Faollashtirish qanday ishlaydi

1. «Kod yuborish» bosilganda ilova sozlangan HTTPS litsenziya xizmatining
   `/request` manziliga kiritilgan ism va qurilmadan hosil qilingan identifikatorni
   (`installationId`) yuboradi. Ism shaxsni tasdiqlovchi hujjat emas.
2. Xizmat 6 raqamli kod yaratadi. Sozlangan Telegram suhbatiga ism, qisqartirilgan
   identifikator xeshi va kodni yuboradi. Ustoz kodni oʻquvchiga aytadi.
3. Oʻquvchi kiritgan kod va `installationId` HTTPS orqali `/verify` ga yuboriladi.
   Kod 10 daqiqa amal qiladi, 5 notoʻgʻri urinishdan keyin bloklanadi.
4. Xizmat ECDSA P-256 imzoli ruxsat qaytaradi. Ilova imzoni va qurilma mosligini
   tekshirib, `license-v2.json` fayliga saqlaydi. Ruxsat 365 kunga beriladi;
   yangilash qolgan muddat ustiga 365 kun qoʻshadi. Amaldagi ruxsat bilan odatiy
   oʻqish oflayn ishlaydi. Dastlabki faollashtirish va yangilash uchun aloqa kerak.

Qurilma identifikatori kompyuter nomi, OS foydalanuvchi nomi, platforma va
arxitekturadan xeshlash orqali hosil qilinadi. Bu toʻrtta xom qiymat litsenziya
soʻrovining alohida maydonlari sifatida yuborilmaydi. Identifikator anonimlik
kafolati emas: u shu oʻrnatishni qayta tanish uchun ishlatiladi.

Ushbu paketdagi oqim **litsenziya xizmatini talab qiladi**. Faqat Telegram botini
sozlash yetmaydi. Bu hujjat xizmat allaqachon joylashtirilgan yoki jonli Telegram
yetkazilishi sinovdan oʻtganini bildirmaydi. Bot tokeni va imzolashning maxfiy
kaliti xizmat tomonda; ishstol ilovasiga xizmat manzili va ochiq kalit beriladi.

## Xizmat va Telegramda qoladigan maʼlumotlar

SQLite bazasida identifikator xeshi, ism, kod xeshi, muddat va urinishlar,
ishlatilganlik holati, imzoli ruxsat va uning amal qilish muddati saqlanadi.
Ruxsat ichida toʻliq `installationId` va ism mavjud. Ulanish IP manzili xizmatga
koʻrinadi; tezlik cheklovi jadvalida uning xeshi saqlanadi. Eskirgan cheklov
qatorlari keyingi soʻrovlar vaqtida tozalanadi. Reverse proxy va hostingning
alohida jurnallari operator sozlamalariga bogʻliq.

Kod muddati tugashi butun aktivatsiya yozuvini oʻchirmaydi: joriy kodda
aktivatsiya yozuvlari uchun avtomatik saqlash muddati yoki oʻchirish vazifasi yoʻq.
Telegram xabarlari va xizmat operatorining zaxira nusxalari ham alohida qolishi
mumkin. Telegram maʼlumotlarni oʻz siyosati asosida qayta ishlaydi:
https://telegram.org/privacy . Suhbatga kirish huquqi boʻlganlar xabarni koʻradi.

Xizmat operatori tarqatishdan oldin masʼul aloqa kanalini, amaliy saqlash muddatini,
SQLite/zaxiralar/Telegramdan oʻchirish tartibini belgilashi va foydalanuvchiga
yetkazishi kerak. Ushbu versiya bularni avtomatik bajarmaydi. Aktivatsiya
maʼlumotini oʻchirish uchun kod bergan Mirae Academy maʼmuriga murojaat qiling.
Texnik muammo: https://github.com/miraeuz/learing-map/issues . Ochiq issue ichiga
ism, kod, token yoki zaxira nusxasini joylamang.

## Zaxira, tozalash va oʻchirish

Sozlamalardagi JSON zaxira asosiy oʻqish holatini, jumladan qaydlarni oʻz ichiga
oladi. **Kitob oʻqish joylari, PDF masshtabi, litsenziya fayllari va oyna holati
unga kirmaydi.** Zaxira faylini boshqalarga bersangiz, uning ichidagi maʼlumotlar
ham ularga oʻtadi.

«Natijalarni tozalash» ism, mavzu/rang sozlamasi, interfeys masshtabi, qaydlar va
yon panel holatini saqlab qoladi. Kitob holati va litsenziyani oʻchirmaydi.
Windows oʻchirgichi ham bu versiyada foydalanuvchi maʼlumotini avtomatik oʻchirmaydi.

Barcha mahalliy maʼlumotni oʻchirish uchun kerakli zaxirani oling, ilovani yoping
va Electron `appData` papkasidagi `Mirae-Academy` katalogini oʻchiring. Windowsda
odatda `%APPDATA%\Mirae-Academy`, macOSda `~/Library/Application Support/Mirae-Academy`,
Linuxda `$XDG_CONFIG_HOME/Mirae-Academy` yoki `~/.config/Mirae-Academy`.
Bu qaytarib boʻlmaydigan mahalliy oʻchirish; keyingi ishga tushirishda yana
faollashtirish kerak boʻlishi mumkin. Xizmat yoki Telegram yozuvlari oʻchmaydi.

Qoʻshimcha mahalliy fayllar: `license-last-seen.json` (soat ortga surilganini
tekshirish uchun vaqt belgisi), `window-state.json` (oyna holati), Electron keshi.

## English summary

This notice covers the Academy desktop code in this package. Learning data stays
local unless the learner exports it or writes code that makes network requests.
Activation/renewal uses a separate HTTPS Node/SQLite service, which sends a name,
code and abbreviated identifier hash to the configured Telegram chat. The teacher
passes the code to the learner; the service returns a device-bound signed receipt.
The client does not send raw hostname/OS fields or a separate request ID. Server
activation records have no automatic deletion schedule in this version. Progress
reset and uninstall do not erase all local data or server/Telegram records. JSON
backup excludes book positions, PDF zoom, licence and window state. The operator
must supply its actual retention/deletion policy before distribution.
