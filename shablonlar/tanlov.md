# Shablon: ochiq tanlov yozuvi

Fayl: `imkoniyatlar/<muddat>-<qisqa-nom>.md`, masalan `2027-02-28-yaponiya-kichik-grantlar.md`. Sana — ariza topshirishning oxirgi kuni. Bitta tanlov — bitta fayl.

Doimiy qabul qilinadigan dasturlar bu yerga yozilmaydi (ularning muddati yo'q) — ular fond yozuvida `muddat_turi: doimiy` bo'lib turadi.

````markdown
---
fond: "yaponiya-elchixonasi-kusanone"   # fondlar/ dagi fayl nomi, kengaytmasiz; yozuv oldindan bor bo'lishi shart
tanlov: "Tanlov nomi (o'zbekcha)"
tanlov_asl: "Original call title"
muddat: 2027-02-28
muddat_izoh: "Toshkent vaqti bilan 18:00"       # rasmiy vaqt mintaqasi va Toshkent vaqti
grant_min: null
grant_max: null
valyuta: null
ariza_tili: [en]
elon: "https://…"                               # rasmiy e'lon sahifasi
tekshirilgan: 2026-12-22
tayyorlik: hujjat-yetishmaydi   # tayyor | hujjat-yetishmaydi | royxatdan-otish-kerak | mos-emas
holat: ochiq                    # ochiq | yopildi | noaniq
moslik_bali: 80                 # moslik-bali.md bo'yicha; muddat mezoni shu tanlovga qarab qayta hisoblanadi
konsepsiyalar: [K02]
---

## Shartlar
Kimlar qatnasha oladi; mavzu; hajm; davomiyligi; o'z hissasi (hamkor moliya); nimaga berilmaydi.

## Talab qilinadigan hujjatlar
Ro'yxat, har biri: qaysi tilda, bizda bormi (bor / yo'q / noma'lum).

## Baholash mezonlari
E'londa bo'lsa — ballari bilan; bo'lmasa «e'lon qilinmagan».

## Ariza shakli
Qayerda, qaysi til, belgi chegaralari, oldindan ro'yxatdan o'tish.

## Tayyorlik: nima bor, nima yetishmaydi
Nega aynan shu `tayyorlik` belgisi qo'yildi; egasi muddatgacha nimaga ulgurishi kerak (sanalar bilan). Ball fond yozuvidagidan farq qilsa — qaysi mezon va nega.
````

Qoidalar:

- Muddat faqat rasmiy e'londan. `muddat` va fayl nomi — rasmiy sana va Toshkent (UTC+5) sanasidan ertarog'i; ikkalasi soati bilan `muddat_izoh` da yoziladi.
- Muddati o'tgan tanlov o'chirilmaydi: `holat: yopildi`.
- O'tgan yilgi tanlov «ochiq» deb yozilmaydi. Keyingi turi kutilayotgan bo'lsa — fond yozuvida aytiladi.
