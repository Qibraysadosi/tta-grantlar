# K-C — K04, K05, K10, K11 konsepsiyalari: mustaqil tekshiruv

Sana: 2026-12-22. Veb-so'rovlar: 0. Tuzatishlar fayllarning o'zida, commit qilinmagan.

| Fayl | Hukm | Tuzatildi | Qoldi |
|---|---|---|---|
| K04-hamkorlik-maydonini-kengaytirish.md | **tuzatildi** | 2 muhim, 6 mayda | 5 |
| K05-malakani-baholash-va-tan-olish.md | **tuzatildi, bitta asosiy savol ochiq** | 2 muhim, 7 mayda | 4 |
| K10-hamkorlik-markazi-modeli.md | **tuzatildi** | 2 muhim, 5 mayda + 2 topshiriq | 3 |
| K11-yashil-ish-orinlari-konikmalari.md | **tuzatildi, xavfsizlik bo'yicha qaror kerak** | 2 muhim, 5 mayda | 3 |

**Arifmetika: xato topilmadi.** Byudjet jadvallaridagi 208 hisob (satr = narx × miqdor, guruh jami, ma'muriy, moslashtirish, jami, K10 da davlat va donor ulushi) fayldan o'qilib, `narxlar.md` narxlari bilan qayta hisoblandi. Dollar (12 071), bir kishiga xarajat, foizlar va 5–6-bo'lim sonlari ham mos. Skript: `/home/claude/ish/tekshiruv/skript/kc_hisob.py` (faqat o'qiydi, qayta ishlatsa bo'ladi).

**Boshqa bandlar.** faktlar.yaml da yo'q da'vo yo'q; «Hamkorlik markazi» hamma joyda taklif deb yozilgan; «Hamkorlik maydoni» natijasi to'qilmagan; oluvchi (Toshkent viloyati bo'linmasi) to'rtala faylda to'g'ri; statistika bank matniga mos. `tools/tekshir.py --fayl`: to'rtalasida 0 xato, 0 ogohlantirish.

**Hajm.** Jadvalsiz matn: K04 ≈ 890, K05 ≈ 1 180, K10 ≈ 1 270, K11 ≈ 1 090 so'z (1 500 dan kam). Lekin har fayl jadvali bilan 40–75 so'zga uzaydi; eng ko'pi K10, asosan zid dalil hisobiga.

## 1. K04

Tuzatildi (eski → yangi):

1. [muhim] 10-bo'lim: «O'rta va kattaga mos xorijiy grant bazada hali yo'q» → eskirgan gap edi. Bazada K04 belgili fondlar bor: Yevropa Ittifoqi tanlovi (2027-01-29 gacha, sherik bo'lib), Yevropa, AQSh va BMT demokratiya jamg'armalari. Havolasi, «mustaqil tekshirilmagan» belgisi va mavzusi siyosiy ekani bilan yozildi. SlovakAid yozilmadi: O'zbekiston ro'yxatida yo'q.
2. [muhim] 4-bo'lim, 1-faoliyat: «buyurtma yopiladi, … joyga 12 oylik kelishuv olinadi» → «davlat buyurtmasi yopilgani va joy kelishuvi tekshiriladi». Buyurtmani yopish yangi donor puliga yozilsa, 6-bo'limdagi «davlat to'lagani yangi donorga yozilmaydi» chegarasi buziladi; joy kelishuvi 9-bo'limda shartnomadan oldin deyilgan.
3. 9-bo'lim: «yozma kelishuv» → «butun loyiha muddatiga yozma kelishuv» (katta variant 24 oy, 12 oylik kelishuv yetmaydi).
4. Narx kodlari: yurist → N25, aloqa-kommunal-tozalash → N26; «kodsiz narx — taxmin» → «mikrogrant summasi — taxmin».
5. 6-bo'lim: katta variant 100 000 dollardan yuqori, lekin tashqi baholash yo'q edi (09-tartib, 4.8-band) → «monitoringning 20 kuni — tashqi baholash (taklif)». Summa o'zgarmadi.
6. 6-bo'lim, «Chegara»: «40 dan ortiq institut uchun seminarlar» → «… (buyurtma talabi)»: natija deb o'qilmasin.
7. 5-bo'lim: UZTIRA qisqartmasi ochildi.
8. 2-bo'lim: bitta gap qisqartirildi.

Qoldi:

- Demokratiya jamg'armalari (NED, EED, UNDEF) K04 uchun ko'riladimi? Fond yozuvlarida davlat bilan ishlashga xavf aytilgan.
- 20 kunlik tashqi baholash — mening taklifim: 62 kun = 42 markaz-oy + 20 deb oldim.
- O'rta variantda (46 000 dollar) audit yo'q, K05, K10 va K11 ning o'rtasida bor (25 mln so'm). Bir xil qoida kerak.
- Kichik variant 12 oy, shablonda 6–9 oy.
- Kichik variant 241 mln so'm, 2026-yildagi eng kichik ijtimoiy buyurtma esa 340 mln: kichik uchun tashabbusli loyiha realroq.

## 2. K05

Tuzatildi:

1. [muhim] 7-bo'lim: 02-siyosat 4.4-bandining 2-sharti (ijrochida tajriba, jihoz, ruxsatnoma bo'lishi) tushib qolgan edi → «yangi markaz ularni ko'rsatmaguncha mustaqil markaz tanlanadi».
2. [muhim] 7-bo'lim: bog'liq markazga 81 va 259,2 mln so'm o'tadi, lekin ochiq tanlov aytilmagan → «50 mln so'mdan yuqorisiga ochiq tanlov o'tadi (03-hujjat)». K10 da shu qoida bor edi.
3. «rais shartnoma imzolamaydi, … to'lovni tasdiqlamaydi» → «shartnoma va to'lovni belgilangan a'zo imzolaydi, rais ishni qabul qilmaydi» (4.4-band, 6–9-qadamlar).
4. «kasb eksperti … (taxmin, narxlar jadvalida yo'q)» → N23; kurs guruhi va video satrlariga N05, N10, N14, N18.
5. «mayda jihoz (taxmin)» → «4 / 8 / 24 ta yordamchi vosita (N29)»: 2, 4 va 12 mln so'mga teng, summa o'zgarmadi.
6. 10-bo'lim: Xalqaro mehnat tashkiloti «tekshirilmagan nomzod» edi → bazada yozuvi bor, nodavlat tashkilotga grant topilmagan.
7. 10-bo'lim: yopilmagan kovorking buyurtmasi to'siq bo'lishi mumkinligi qo'shildi.
8. 1-bo'lim: manbasiz «hujjati yo'q» gapiga «(taxmin)»; «02- va 09-hujjatlar» → «02-, 03- va 09-hujjatlar».
9. 1-bo'lim: bitta gap qisqartirildi.

Qoldi:

- **Asosiy yo'l.** Rejadagi markaz hali ochilmagan, tajribasi yo'q: siyosat bo'yicha hozir pul ololmaydi. Matn esa uni birinchi, mustaqil markazni «zaxira» deb ko'rsatadi. Ularni almashtirish mazmun o'zgarishi, shuning uchun tegmadim.
- O'rta va kattada ochiq tanlov (e'loni kamida 10 ish kuni) 1-oyga sig'masligi mumkin: arizadan oldin o'tkazilsin yoki reja surilsin.
- Fond deyarli yo'q, ruxsat tartibi [TEKSHIRILSIN]: hozircha ariza bosqichiga chiqarmaslikni tavsiya qilaman.
- S43 zid dalili bankda K05 uchun ham belgilangan, bu yerga qo'shilmadi (topshiriqda faqat K10 edi).

## 3. K10

Topshiriq bo'yicha qo'shildi:

- 1-bo'lim, «Zid dalil»: 10,5 va 22,7 foiz, havolasi bilan; kasb faqat yozma talab bergan ish beruvchilar bo'yicha ochiladi.
- «Egasi uchun shart» 3-bo'limdan hujjat boshiga ko'chirildi: «puli yozma tasdiqlangan o'rinlar soncha, ko'pi bilan 500 kishi».

Tuzatildi:

1. [muhim] 10-bo'lim, tashabbusli loyiha: ikki shart tushib qolgan edi → «har mezon bo'yicha baho ijobiy» va «pul faqat organning byudjetdan tashqari mablag'idan».
2. [muhim] 7-bo'lim: «bog'liq markazlar guruhlarning yarmidan ko'pini olmaydi» → «o'rta va kattada …». Kichikda bitta guruh bor, matn esa uni bog'liq markaz olishi mumkin deydi (37,4 mln so'm): qoida o'ziga zid edi.
3. 5-bo'lim: 6 oylik bandlik «kichikda» loyihadan keyin o'lchanadi → «va qolgan variantlarning oxirgi oqimida». 4-bo'lim jadvaliga ko'ra oxirgi oqim 8- va 20-oyda tugaydi, 6 oylik natija 14- va 26-oyga to'g'ri keladi.
4. 9-bo'lim: «kelishuvsiz kasb ochilmaydi» → «ish beruvchining yozma talabisiz …» (1-bo'lim bilan bir xil).
5. Dubai Cares: «kattalar bosqichi yo'q» qo'shildi (fond yozuvidan; loyiha 18 yoshdan kattalar uchun).
6. TAXMINIY belgisi: xarajat formulasi, hisob sarlavhasi, bog'liq markazga summa.
7. Uchta gap qisqartirildi.

Qoldi:

- **S43 ning ma'nosi.** Raqam sohalar orasidagi farqni ko'rsatmaydi, faqat kadr ta'limi ko'p korxona uchun birinchi to'siq emasligini aytadi. Shuning uchun «ehtiyoj hamma sohada bir xil emas» o'rniga «ehtiyojni hamma sohada bir xil deb bo'lmaydi» deb yozdim.
- Xona oylari: o'rtada 24, kattada 100, kurs oylari bo'yicha esa 18 va 90 kerak. Farqi 36 va 60 mln so'm (davlat ulushi). Tayyorgarlik oylari uchunmi — muallif izoh bersin yoki kamaytirilsin.
- O'rta va kattadagi donor ulushiga (655 mln va 1,97 mlrd so'm) aniq mos fond yo'q.

## 4. K11

Hayot xavfsizligi: ruxsatsiz odam jonli tarmoqqa ulamasligi aniq yozilgan edi. Balandlikda ishlash sharti to'liq emas edi.

Tuzatildi:

1. [muhim] 3-bo'lim, xavfsizlik qoidalari:
   - «ruxsatli tashkilot ulaydi» → «faqat ruxsatli tashkilot ulaydi»;
   - balandlik ruxsati va tibbiy ko'rik [TEKSHIRILSIN] edi, unga qadar nima qilinishi yo'q edi → «aniqlanib, hujjati olinmaguncha hech kim tomga chiqmaydi»;
   - ikkinchi instruktorga talab yo'q edi → «balandlik darsidan o'tgan»;
   - kompaniyadagi amaliyot qoidadan tashqarida edi → «ham shunday (kelishuvga yoziladi): o'quvchi tomga ustozsiz chiqmaydi».
2. [muhim] 10-bo'lim: bazadagi K11 belgili Global ekologik jamg'arma kichik grantlari yo'q edi → qo'shildi (50 000 dollargacha, o'rta variant). Global Youth Mobilization yozilmadi: 5 000 yevro, sherik kerak.
3. Yulduzchali «unda yo'q, taxmin» narxlari → N31 (trener), N32 (himoya to'plami), N33 (o'lchov asboblari), N34 (5 kVt tizim), N35 (sug'urta); eskirgan izoh olib tashlandi.
4. 9-bo'lim: faqat brigada haqida edi → «yakka usta ham ulashni unga topshiradi».
5. 5-bo'lim: 6 oylik natija boshqa variantlarning kech tugagan guruhlarida ham loyihadan keyin beriladi.
6. 10-bo'lim: tashabbusli loyihaga «byudjetdan tashqari mablag' bo'lsa» sharti; 7-bo'limdagi summaga TAXMINIY.
7. Uchta gap qisqartirildi.

Qoldi:

- **Tomda xavfsizlikni kim kuzatadi?** Hozir — Rais bilan bog'liq markaz o'qituvchisi (N05), balandlik tajribasi haqida ma'lumot yo'q. Balandlik treneri (N31) kuzatsa, har guruhga taxminan 1 mln so'm qo'shiladi (24 soat × 40 000). Buni tavsiya qilaman, byudjet o'zgargani uchun qaror sizniki.
- Amaliyot 10 ish kuni, har ustozga esa 20 soat haq hisoblangan. Qolgan vaqtda kim nazorat qilishi kompaniya kelishuvida yozilsin.
- Global ekologik jamg'arma o'z hissa va ustavda mos maqsad so'raydi: ikkalasi ham noma'lum.

## 5. Boshqa faylda ko'rindi (tegilmadi)

K12, 173-qator: tashabbusli loyiha gapida ham «organda byudjetdan tashqari mablag' bo'lsa» sharti yo'q.
