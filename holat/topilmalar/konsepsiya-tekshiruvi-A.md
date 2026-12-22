# K-A: K01, K03, K07, K12 mustaqil tekshiruvi

Sana: 2026-12-22. Veb: 0. Arifmetika skript bilan (narxlar `narxlar.md` dan, miqdorlar fayl jadvallaridan o'qildi). `tools/tekshir.py`: to'rttala faylda 0 xato, 0 ogohlantirish. Commit qilinmadi.

## Xulosa

| Fayl | Hukm | Jami, mln so'm (kichik / o'rta / katta) | AQSh dollari | Bir kishiga, mln so'm |
|---|---|---|---|---|
| K01 | tuzatildi, qaror kerak | **243,7 / 658,6 / 1 208,7** (eski 238,1 / 653 / 1 203,2) | 20 200 / 54 600 / 100 100 | 6,09 / 5,49 / 5,04 |
| K03 | tuzatildi, qaror kerak | 393,5 / 750,4 / 1 514,8 (o'zgarmadi) | 32 600 / 62 200 / 125 500 | 9,8 / 9,4 / 9,5 |
| K07 | tuzatildi, qaror kerak | 325,9 / 975,6 / 1 970,5 (o'zgarmadi) | 27 000 / 80 800 / 163 200 | 8,1 / 8,1 / 8,2 |
| K12 | tuzatildi (mayda), qaror kerak | 388,7 / 814,5 / 1 604,7 (o'zgarmadi) | 32 200 / 67 500 / 132 900 | 8,6 / 9,1 / 8,9 |

Tekshiruvdan oldingi matnda arifmetik xato topilmadi: har satr, foiz, jami, dollar, bir kishiga xarajat, 5- va 6-bo'lim sonlari bir-biriga mos edi. Birlik narxlari kodlar bilan bir xil.

## K01

**Qaror bo'yicha qo'shildi (N27, 5 mln, har variantga bitta):**

| Joy | Eski | Yangi |
|---|---|---|
| Moslashtirish | 8,56 / 23,47 / 43,25 | 8,76 / 23,67 / 43,45 |
| Ma'muriy | 15,58 / 42,72 / 78,71 | 15,94 / 43,08 / 79,08 |
| Jami | 238,1 / 653 / 1 203,2 | 243,7 / 658,6 / 1 208,7 |
| Dollar | 19 700 / 54 100 / 99 700 | 20 200 / 54 600 / 100 100 |
| Bir kishiga | 5,95 / 5,44 / 5,01 (493 / 451 / 415 dollar) | 6,09 / 5,49 / 5,04 (505 / 455 / 417) |
| O'rtada taqsimot | 1,68 + 1,19 + 2,57 | 1,7 + 1,2 + 2,6 |
| Ishga joylashgan bir kishiga | 19,8 / 18,1 / 16,7 | 20,3 / 18,3 / 16,8 |
| Bog'liq markazga | 18 / 36 / 72 mln, «6–8 foiz» | 18 / 36 / 72 mln, 7 / 5 / 6 foiz |
| Tarjimon soati | 57 | 58 |

- Ikkinchi katta odam yozildi: hamkor markazning navbatchi xodimi, grantdan haq olmaydi, u ham oldindan tekshiriladi (05-siyosat, 4.3 va 4.4).
- **Taxmin (men qo'shdim):** jihozni assotsiatsiya xarid qiladi, markaz almashsa ko'chiriladi. Shuning uchun u bog'liq markaz ulushiga kirmaydi. Markazga vaqtincha qo'yilishi 02-siyosat 4.4 bo'yicha Raissiz tasdiqlanadi.

**Boshqa tuzatishlar:**

- «jihoz puli hisobda yo'q», «sug'urta narxi byudjetda hali yo'q» → N27 satri; «sug'urta (N35) byudjetga hali kiritilmagan».
- Ijara kattada 72 mln: 03-tartib bo'yicha 50 mln so'mdan yuqorisiga ochiq tanlov kerak → himoya choralariga qo'shildi.
- «Bazada pul beradigan mos manba hozircha bitta» → «hajmi aniq va yetadigan pul manbasi hozircha bitta» (bazada yangi yozuvlar bor, 8-band).
- «Hamkorlik maydoni» yopilmaguncha ariza to'silishi mumkinligi qo'shildi (K03 da bor edi).
- UZTIRA ochib yozildi; K03, K07, K12 dan farqi bitta gapda; takror gaplar qisqartirildi.

## K03

- «jihoz … (taxmin, narxlar ro'yxatida yo'q)» → N27 (bitta, kattada ikkita).
- Bog'liq markazga: «21–22 foiz», summasiz → 82,8 / 165,6 / 331,2 mln so'm. Foiz to'g'ri edi, lekin faqat 120 soatlik kurs va xonalar bo'yicha; «o'qituvchi va usta» satrining hammasi olinsa 23–25 foiz chiqardi. Endi asosi aniq.
- Katta variant 100 000 dollardan oshadi: 09-tartib 4.8 talab qilgan tashqi baholash yozildi (monitoring puli ichidan 20 kun, summa o'zgarmadi).
- Ijtimoiy reyestr izohlandi, «dollar» → «AQSh dollari», K01 dan farqi qo'shildi, o'z-o'zidan ma'lum bitta gap olindi.

## K07

- «narxlar.md da yo'q, taxmin» → N30.
- Ichki ziddiyat: «K05 ishlasa, sinov o'sha yerda» va «sinovni bog'liq tashkilot o'tkazmaydi». → «K05 ishlasa va baholovchisi rais bilan bog'liq bo'lmasa».
- «navbatdagi nomzodlar tekshirilmagan: … Xalqaro mehnat tashkiloti» eskirgan (bazada yozuvi bor, NNTga kichik grant topilmagan) → u olindi, qolgan ikkitasi [TEKSHIRILSIN].
- Tashkilotning to'liq nomi yo'q edi → qo'shildi. K01 va K03 dan farqi va «Hamkorlik maydoni» sharti qo'shildi.

## K12

- UZTIRA ochib yozildi, bog'liq markaz summasi va 78 mln yoniga TAXMINIY qo'yildi, ikki gap qisqartirildi. Boshqa xato topilmadi.

## Tekshirildi, muammo yo'q

- **Statistika** bank matniga mos: yil, yosh oralig'i, usul (model, so'rov, baho) saqlangan; «Arizaga yozilmaydi» jadvalidagi raqamlar ishlatilmagan. Asl manbalar qayta ochilmadi.
- **Tashkilot:** `faktlar.yaml` da yo'q da'vo topilmadi; markazlar ishi assotsiatsiyaniki deb yozilmagan; 500 kishilik taklif bu to'rt faylda umuman yo'q.
- **Muddat:** hamma variant sig'adi. Oxirgi oqimning 6 oylik natijasi loyihadan keyin chiqadigan joylar ochiq aytilgan.
- **Takror:** guruh va yondashuv har xil, farqi endi har faylda 1 gapda; K12 «bir odam bittasiga yoziladi» deydi.

## Boshqaruvchi qarori kerak

1. **K07, bolalar xonasi.** Jihoz (N27) byudjetda yo'q, qarovchi bitta, ikkinchi katta odam yozilmagan. N27 qo'shilsa (1 / 1 / 2 xona): 331,5 / 981,2 / 1 981,7 mln so'm; 27 500 / 81 300 / 164 200 dollar; bir kishiga 8,29 / 8,18 / 8,26 mln.
2. **K12, bolalar xonasi.** Qarovchi bitta, ikkinchi katta odam yozilmagan. K01 dagi qaror qo'llansa, byudjet o'zgarmaydi.
3. **K01, amaliyot sug'urtasi (N35).** Qo'shilsa: 247,0 / 668,6 / 1 228,8 mln so'm; 20 500 / 55 400 / 101 800 dollar.
4. **Audit har xil.** K03 o'rtada yo'q (qolgan uchtasida bor): qo'shilsa 779,6 mln, 64 600 dollar, bir ayolga 9,74 mln. K01 kattada 21 oyga bitta, K07 (20 oy) va K12 (21 oy) da ikkita: K01 ga ikkinchisi qo'shilsa 1 236,5 mln, 102 400 dollar.
5. **Tarjimon puli yetmaydi.** `narxlar.md` va 07-siyosat: «Moslashtirish» haqiqiy narxdan kam bo'lmasin. K01 kichikda 8,8 mln bor, 240 soatga 36 mln kerak; K07 kichikda 11,7 mln bor, 120 soatga 18 mln kerak. K03 va K12 bu qoidani bajargan.
6. **K01 da boshqaruv ulushi katta.** Rahbar, buxgalter, tekshiruv, audit va ma'muriy birga 39 / 42 / 39 foiz; qolgan uch faylda 26–35 foiz. Donor e'tiroz qilishi mumkin.
7. **Xona haqi.** K03 da 54 / 108 / 216, K07 da 36 / 108 / 108, K12 da 36 / 72 / 72 mln so'm bog'liq markazga o'tadi. Markaz «hamkor ijrochi» deb olinsa, bu xarid emas; ijara deb olinsa, 50 mln so'mdan yuqorisiga ochiq tanlov kerak. Hamma konsepsiyada bir xil yechim kerak.
8. **Fondlar ro'yxati bazadan orqada.** K03 ga UNDP kichik grantlari (71 ball, 8 000 dollargacha) va Chexiya elchixonasi (72 ball, 200–500 ming chex kronasi) ro'yxatdagi Niderlandiyadan (53 ball) yaqinroq; ikkalasining oxirgi qabuli yopilgan. K01 da UNDP, Dubai Cares, Rotary va boshqalar, K12 da Rotary va Eurasia Foundation yo'q. Ko'pi hali «yangi» holatda, shuning uchun qo'shmadim.
9. **Yangi narx kodi kerak:** K12 dagi asbob to'plami (mikrofon, chiroq, shtativ), 5 mln so'm, hozir kodsiz «taxmin».

**Maydaroq:** bolalar xonasi xavfi K01, K07, K12 ning «Xavflar» jadvalida yo'q (K03 da bor); ish topishga yordam uchun ruxsatnoma savoli K03 va K12 da yo'q (K01, K07 da bor); «Rais» va «Boshqaruv organi» K01, K12 da bosh harf bilan, K03, K07 da kichik harf bilan.

## Hajm

So'z soni (havolalarsiz, jadval bilan): K01 1 844 → 1 876, K03 1 708 → 1 716, K07 1 846 → 1 866, K12 1 924 → 1 922. Uch faylda hajm biroz oshdi: K01 da asosan topshirilgan qo'shimchalar (jihoz satri, ikkinchi katta odam) sabab, K03 va K07 da farqi haqidagi gap, tashkilotning to'liq nomi va yangi shartlar sabab. To'rttalasi ham shablondagi 1 500 so'zdan uzun edi va shundayligicha qoldi.
