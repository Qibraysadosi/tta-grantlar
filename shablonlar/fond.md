# Shablon: fond yozuvi

Fayl: `fondlar/<qisqa-nom>.md` — kichik lotin harflar, raqam va tire (masalan `yaponiya-elchixonasi-kichik-grantlar.md`). Bitta fondning bir nechta mustaqil dasturi bo'lsa — har dastur alohida fayl.

Pastdagi blokni nusxalang; `#` bilan boshlangan izohlarni olib tashlang. Hech bir maydon tashlab ketilmaydi. Noma'lum bo'lsa:

- `noaniq` — geografiya_mos, ariza_beruvchi_mos, muddat_turi, ariza_tili (`[noaniq]`);
- `null` — grant_min, grant_max, valyuta, hamkor_moliya, keyingi_muddat, ariza_usuli, royxatdan_otish, mamlakat;
- mos konsepsiya bo'lmasa — `[]`. Qolgan maydonlar doim to'ldiriladi.

Matn 250–500 so'z: egasi telefonda o'qiydi.

````markdown
---
nomi: "Fond yoki dastur nomi (o'zbekcha)"
nomi_asl: "Original name"
toifa: F02                 # F01 … F11
turi: grant                # grant | ijtimoiy-buyurtma | subsidiya | in-kind | mukofot | salohiyat | sheriklik
mamlakat: "Yaponiya"
sayt: "https://…"          # dasturning o'z sahifasi (bosh sahifa emas)
yonalishlar: [kasbiy-talim, yoshlar]
geografiya_mos: ha         # ha | yoq | noaniq
ariza_beruvchi_mos: ha     # ha | sherik-bilan | yoq | noaniq
grant_min: 5000            # son yoki null (bo'shliqsiz)
grant_max: 50000           # son yoki null
valyuta: USD               # yoki null
hamkor_moliya: null        # matn yoki null
muddat_turi: yillik        # doimiy | yillik | bir-martalik | noaniq (faqat joriy tur yopilgan bo'lsa ham shular; dastur butunlay yopilgan bo'lsa — fond-qisqa.md)
keyingi_muddat: null       # YYYY-MM-DD yoki null; faqat rasmiy e'lon qilingan sana
ariza_tili: [en]
ariza_usuli: "onlayn portal"
royxatdan_otish: null      # matn yoki null
manbalar:
  - "https://…"            # o'zingiz ochib ko'rgan rasmiy sahifalar
tekshirilgan: 2026-12-22   # bugungi sana
ishonch: yuqori            # yuqori | orta | past (qoidalar.md 6-bo'lim)
moslik_bali: 80            # jadvaldagi «Jami» bilan bir xil
mehnat_hajmi: orta         # past | orta | yuqori
holat: yangi               # yozuvchi doim «yangi» qo'yadi; mos-emas va yopiq — fond-qisqa.md
konsepsiyalar: [K01, K03]
---

## Qisqacha
3–5 gap: bu kim, nimani qo'llab-quvvatlaydi, bugun ishlayaptimi.

## Kim ariza bera oladi
Rasmiy shartlar, o'z so'zingiz bilan. Oxirida mahalliy NNT uchun aniq xulosa: bera oladi / sherik bilan / bera olmaydi / noaniq.

## Nimani moliyalashtiradi va qancha
Yo'nalishlar, hajm, muddat, ruxsat etilmagan xarajatlar, o'z hissasi (hamkor moliya) talabi.

## Qanday ariza beriladi
Qadamlar, shakl, til, hujjatlar, joriy yoki keyingi muddat, qaror qancha vaqtda chiqadi.

## Mintaqada oldin kimni qo'llab-quvvatlagan
Topilsa, manbasi va yili bilan; topilmasa — «topilmadi».

## UZTIRA uchun
Qaysi konsepsiya mos va nega (2–3 gap). Keyin jadval:

| Mezon | Ball | Dalil |
|---|---|---|
| Mavzu mosligi (30) | 26 | … |
| Ariza beruvchi mosligi (20) | 18 | … |
| Geografiya (15) | 15 | … |
| Grant hajmi (10) | 9 | … |
| Muddat qulayligi (10) | 6 | … |
| Yutish ehtimoli (10) | 4 | … |
| Ariza mehnati (5) | 2 | … |
| **Jami** | **80** | |

## Xavf va cheklovlar
Nima to'sqinlik qilishi mumkin. Oxirida bitta qator: «Aniqlash kerak: …» — topilmagan narsalar.
````

`yonalishlar` uchun kalitlar: `kasbiy-talim`, `ishsizlar`, `nogironlik`, `yoshlar`, `ayollar`, `raqamli`, `fuqarolik-jamiyati`, `migrantlar`, `talim-innovatsiya`, `malaka-tan-olish`, `yashil`.

`konsepsiyalar` kodlari (`TZ.md` 4.4): K01 kasbga o'qitish va ishga joylashtirish · K02 nogironligi bor yoshlar · K03 ayollar · K04 «Hamkorlik maydoni» · K05 malakani tan olish · K06 sun'iy intellekt savodxonligi · K07 qaytgan migrantlar · K08 onlayn kurslar · K09 bolalar to'garaklari · K10 «Hamkorlik markazi» · K11 yashil ko'nikmalar · K12 yoshlar bandligi va tadbirkorligi.

Ball oraliqlari: [moslik-bali.md](moslik-bali.md). Umumiy qoidalar: [qoidalar.md](qoidalar.md).
