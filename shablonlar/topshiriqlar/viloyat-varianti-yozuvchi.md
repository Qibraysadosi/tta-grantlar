# Topshiriq: davlat granti arizasining 100 mln so'mlik viloyat varianti

Avval o'qi: `shablonlar/topshiriqlar/ariza-yozuvchi.md` (umumiy qoidalar va taqiqlar), `holat/topilmalar/viloyat-tanlovi-2026.md`, `arizalar/jamoat-fondi-davlat-granti/` dagi 01, 03, 05 (.md va .csv), 06, 08.

**Vazifa:** `arizalar/jamoat-fondi-davlat-granti/12-viloyat-varianti.md` va `12-viloyat-byudjet.csv` ni yoz. Boshqa faylga tegma.

**Nega:** asosiy ariza 167 mln so'mlik, viloyat tanlovida esa bir loyihaga 100 mln so'mgacha, muddat 1–6 oy, yo'nalish aniq tuman muammosi sifatida yoziladi. 05 ning 5-bo'limida shu chegara uchun dastlabki hisob bor (99,4 mln, zaxira 63 000 so'm): uni to'liq jadvalga aylantir, lekin zaxirani kattaroq qil (30 foizlik guruh eng qattiq hisobda 29 foizdan oshmasin).

**12-viloyat-varianti.md tuzilishi (1 300 so'zgacha, jadvallar bilan):**
1. Qachon ishlatiladi: viloyat tanlovi e'lon qilinsa va yo'nalishi raqamli xavfsizlik, firibgarlik, yoshlar yoki keksalar himoyasiga yaqin bo'lsa. Mos kelmasa, ishlatilmaydi.
2. Asosiy arizadan farqi — jadval: nima qoldi, nima olib tashlandi (tuman, guruh, video, yo'riqnoma, muddat, natijalar).
3. Ariza matni, tayyor holda, fondning besh baholash guruhi bo'yicha (har biri 120–220 so'z). Urg'u: internet firibgarligi, soxta ovoz va rasm, shaxsiy ma'lumot — o'lchanadigan natija bilan. Arizachi nomi, rais ismi, sayt va oldingi loyiha nomi YOZILMAYDI (fond nomni yashirib baholaydi).
4. Natijalar jadvali: 5–6 ko'rsatkich, boshlang'ich, maqsad, kim va qachon o'lchaydi.
5. Byudjet jadvali: kod, satr, birlik, miqdor, narx, jami, 30/70 guruhi, asos, TAXMINIY belgisi. Grant ≤ 100 000 000 so'm; o'z hissa kamida 10 foiz. Ostida 30/70 hisob: grant ichida va to'liq qiymatdan.
6. Oyma-oy reja (5–6 oy).
7. E'lon chiqqanda o'zgartiriladigan joylar: ro'yxat (5–7 qator).

**Statistika:** faqat asosiy arizada yoki `konsepsiyalar/dalillar/statistika.md` da bor raqamlar («Arizaga yozilmaydi» jadvalidagilar taqiqlangan). Yangi raqam to'qima.
**Hisob:** hamma ko'paytirish va yig'indini python bilan tekshir; md va csv bir xil bo'lsin. CSV ustunlari 05-byudjet.csv niki bilan bir xil.
Tuman nomi noma'lum: `[EGASI TO'LDIRADI: ikki tuman]` — bir marta.
Veb: 0. git ishlatma. Oxirida `python3 tools/tekshir.py --fayl arizalar/jamoat-fondi-davlat-granti`.
QAYTAR (8 qatordan oshmasin): grant va o'z hissa summasi, 30 foizlik guruh ulushi (ikki hisob), qatnashchilar soni, eng zaif 2 joy, o'zing qilgan taxminlar.
