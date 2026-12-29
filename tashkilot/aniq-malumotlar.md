# Aniq ma'lumotlar jadvali: taxminiy sonlarni shu yerda almashtirasiz

**Diqqat: «Hozirgi taxmin» ustunidagi sonlar o'ylab topilgan namuna, hech qanday hisobga tayanmaydi.** Egasi 2026-yil 29-dekabrda ish to'xtamasligi uchun taxminiy son qo'yishni so'radi, aniqlari ish yakunida yoziladi.

**Aniq son qo'yilmaguncha birorta ariza yuborilmaydi.** Donorga noto'g'ri son berilsa, grant bekor qilinishi yoki qaytarib olinishi mumkin.

**«Hamkorlik maydoni» hisobotiga bu jadvaldan birorta son ko'chirmang** (13–17-qatorlar ham). U yerga faqat tashrif daftari va hujjatdagi son yoziladi.

## Qanday ishlatiladi

1. Oxirgi ustunga aniq sonni yozing yoki chatga raqami bilan yuboring: «Son 1: 6, Son 2: 20, Son 13: 210».
2. Keyin `python3 tools/aniqlash.py --almashtir` ishga tushiriladi (buni sun'iy intellekt yordamchi qiladi): son hamma arizada bir yo'la almashadi, yonidagi belgi yo'qoladi.
3. Bilmasangiz, bo'sh qoldiring: arizada `[TAXMIN …]` belgisi turaveradi va u yuborishga tayyor hisoblanmaydi.

Faqat son yoziladi, birligi (kishi, yil, mln so'm) matnda turadi. Ism, STIR, hisob raqami, hujjat raqami va sanasi bu yerga yozilmaydi: repo ochiq.

## Tashkilot

| № | Nima | Kalit | Hozirgi taxmin | Aniq son |
|---|---|---|---|---|
| 1 | Assotsiatsiyada haq oladigan xodimlar | `xodimlar_soni` | 3 | |
| 2 | Assotsiatsiya a'zolari | `azolar_soni` | 15 | |
| 3 | Boshqaruv organi a'zolari, rais bilan | `boshqaruv_soni` | 5 | |
| 4 | Shulardan sizga qarindosh bo'lmagan va o'quv markazlariga aloqasi yo'qlari (ko'p arizada kamida 2 kishi kerak) | `mustaqil_azolar` | 2 | |
| 5 | Doimiy ko'ngillilar | `kongillilar_soni` | 8 | |
| 6 | 2024-yilda assotsiatsiya hisobiga tushgan pul, mln so'm | `byudjet_2024` | 60 | |
| 7 | 2025-yilda, mln so'm | `byudjet_2025` | 90 | |
| 8 | 2026-yilda, mln so'm. 340 mln so'mlik buyurtma ham shu yerda; uni olgan bo'linma alohida yuridik shaxs bo'lsa, buyurtmasiz yozing | `byudjet_2026` | 430 | |

## Jamoa

| № | Nima | Kalit | Hozirgi taxmin | Aniq son |
|---|---|---|---|---|
| 9 | Loyiha rahbarining loyiha yuritish tajribasi, yil | `rahbar_tajriba` | 4 | |
| 10 | Koordinatorning tajribasi, yil | `koordinator_tajriba` | 3 | |
| 11 | Hisobchining tajribasi, yil | `hisobchi_tajriba` | 6 | |
| 12 | Asosiy trenerning dars tajribasi, yil | `trener_tajriba` | 4 | |

## Kovorking («Hamkorlik maydoni»)

| № | Nima | Kalit | Hozirgi taxmin | Aniq son |
|---|---|---|---|---|
| 13 | Ochilgandan beri kelgan odamlar, takrorsiz | `kovorking_odam` | 150 | |
| 14 | Foydalangan tashkilotlar | `kovorking_tashkilot` | 12 | |
| 15 | O'tgan seminar va uchrashuvlar | `kovorking_seminar` | 6 | |
| 16 | Ish o'rinlari | `kovorking_orin` | 20 | |
| 17 | Maydoni, kvadrat metr | `kovorking_maydon` | 80 | |

## Hamkor o'quv markazlari (assotsiatsiyaning o'zi emas)

| № | Nima | Kalit | Hozirgi taxmin | Aniq son |
|---|---|---|---|---|
| 18 | Kursni bitirganlar, jami | `markaz_oqitgan` | 600 | |
| 19 | Shulardan ayollar | `markaz_oqitgan_ayol` | 360 | |
| 20 | Bitirib, ishga kirgan yoki o'zini band qilganlar | `markaz_ishga_kirgan` | 240 | |
| 21 | Kurslar qaysi yildan beri o'tadi | `markaz_boshlangan_yil` | 2023 | |
| 22 | 341-son qaror bilan o'qigan nogironligi bor yoshlar | `markaz_nogironligi_bor` | 20 | |
| 23 | To'garaklarda o'qigan maktab o'quvchilari | `markaz_togarak_bola` | 150 | |
| 24 | O'qituvchilar | `markaz_oqituvchi` | 10 | |
| 25 | O'quv xonalari | `markaz_sinf` | 5 | |
| 26 | Ishlaydigan kompyuterlar | `markaz_kompyuter` | 40 | |
| 27 | Hozir o'qiyotganlar | `markaz_hozir` | 90 | |

## Raqamli

| № | Nima | Kalit | Hozirgi taxmin | Aniq son |
|---|---|---|---|---|
| 28 | Vakansiyalar portaliga oylik tashrif | `portal_tashrif_oy` | 1500 | |
| 29 | uztira.uz ga oylik tashrif | `sayt_tashrif_oy` | 300 | |
