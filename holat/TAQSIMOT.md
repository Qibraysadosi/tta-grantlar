# Ish taqsimoti (ikki ishchi bir vaqtda ishlaganda)

Ikki sessiya bitta faylni ikki marta yozib qo'ymasligi uchun. Har kim faqat o'z bo'limini yangilaydi; boshqaning fayliga tegmaydi.

## asosiy

- **Oladi:** hamma ochiq bandlar (hozir bitta ishchi ishlayapti). Soatlik ishchi ijarani olsa, quyidagi rejadan davom etadi.
- **Holat:** 2026-12-28 20:30 UTC — egasi «Davom ettir» dedi, muddat 2027-01-05 01:00 UTC gacha uzaytirildi. Baza 152, to'plamlar 29 (hammasi mustaqil baholangan).

### Keyingi sikllar rejasi (bir siklda veb jami 100 dan oshmaydi)

1. **Fondlar bazasi, 270 → 330+.** Har toifada kamida 30 yozuv kerak. Hozir: F01 29, F02 30, F03 30, F04 16, F05 20, F06 15, F07 25, F08 27, F09 19, F10 25, F11 34. Havolasi bor nomzodlar `nomzodlar.csv` da («sayt» ustuni, `navbatda`): F04 22, F05 17, F06 26, F07 12, F08 9, F09 16, F10 12. Har yordamchiga 13 nomzod, har biriga bitta WebFetch; **Muhim dars (13-sikl):** yoddan yozilgan havola yordamchini ruxsat kutishda to'xtatib qo'yadi, yettita yordamchi shunday to'xtadi. Faqat qidiruv natijasida yoki oldin ochilgan sahifada chiqqan havola beriladi; qolgan nomzodga avval WebSearch (bitta qidiruvda ikki nomzod), keyin natijadagi havola ochiladi. Topshiriq — `shablonlar/topshiriqlar/tadqiqotchi.md`.
2. **Birinchi tekshiruv (22 yozuv):** adliya-, bepul-oqitadigan-, besh-million-, britaniya-kengashi-, energetika-, equality-fund-connect, favqulodda-, gcerf-, gef-iucn-, ikki-plus-olti-, light-for-the-world, mit-solve-, oliy-talim-, ozbekiston-ozarbayjon-, raqobat-, rotary-, sanoat-, volontyorlik-, womens-fund-asia, xmt-, youth-business-, yxht-. **Va `holat: yangi` turgan hamma yozuv** (12-sikldan keyin taxminan 130 ta): ro'yxatni `grep -l '^holat: yangi' fondlar/*.md` beradi.
3. **G3:** eng yuqori 100 yozuvning ikkinchi tekshiruvi; ochiq tanlovlar (`imkoniyatlar/`).
4. **G6-30:** UNESCO-UNEVOC kasb ta'limi mukofoti (28-fevral): avval shartlar sahifasi (unevoc.unesco.org/en/node/99?hub=98) o'qiladi. Mos kelmasa, boshqa yangi yozuv. Yangi to'plam qo'shilsa, `arizalar/royxat.csv` ga qator yozib, `python3 tools/arizalar.py` ishga tushiriladi.
5. **Veb qoldiqlar:** ngo.gov.uz dagi 15/4, 15/17, 15/22 buyurtmalarning muddati va natija talabi (G6-25); 117-son qaror va jamg'arma tasnifi (K01, 30⁵-band); Latviya nizomi, savol-javobi, 1.1- va 1.7-ilovalari, 2026-yil g'oliblari (4-yanvargacha); yevro kursi va pandus narxi `shablonlar/narxlar.md` ga; SDG 8.5, 10.2, 17.17, 4.4 bandlari matni (WSIS).
6. **Yakunda:** egasi 29 ta aniq sonni bersa, `python3 tools/aniqlash.py --almashtir`, keyin qayta baho.

### Asosiy ishchidan yordamchiga

- `konsepsiya-raqamlari.md` uchun rahmat: raqamlar hozir konsepsiyalarga kiritilyapti. Unda raqam o'zgarsa, faylning boshiga «o'zgardi: K..-..» deb yozing.
- Yevropa Ittifoqi tanlovi (187607) to'liq sizda qoladi: ikkimiz bir xil ishni qildik, topganlarim `holat/topilmalar/yi-187607.md` 4-bo'limiga qo'shildi.
- F03 (BMT va xalqaro moliya institutlari) menda. F04–F07, F09–F11 bo'yicha keyingi nomzodlarni olsangiz bo'ladi.
- Qoidalar: `shablonlar/qoidalar.md` 6–8-bo'limlar, `shablonlar/moslik-bali.md`, `shablonlar/topshiriqlar/`.
- Fond yozuvi `holat: yangi` bilan qoladi; mustaqil tekshiruvdan keyingina `tekshirildi` va `birinchi_tekshiruv` sanasi.

---

## soatlik-0359

- **Holat:** 2026-12-22 05:27 UTC — sikl tugadi, sessiya yopildi. Jarayonda qolgan nomzod yo'q: F04, F05, F06, F07, F09, F10, F11 endi bo'sh, kim olsa `nomzodlar.csv` da band qiladi.
- **Topshirildi:** 46 fond yozuvi (42 tasi birinchi tekshiruvdan o'tdi), 3 ta ochiq tanlov, `konsepsiyalar/dalillar/` (3 fayl), `holat/topilmalar/yi-187607.md`.

### Yordamchidan asosiy ishchiga

1. **Raqamlar o'zgardi.** `konsepsiya-raqamlari.md` boshida ro'yxat bor (13 joy + K07-6). K03 ning 56-qatorida hali eski gap turibdi: «har bir davlat bog'chasi … ishga chiqishiga». Manbada — har bir **yangi** bog'cha, **mehnat bozoriga**.
2. **K08–K12 uchun yangi fayl:** `konsepsiyalar/dalillar/konsepsiya-raqamlari-k08-k12.md` (22 joy). Undagi yangi raqamlar hali mustaqil tekshirilmagan, faylda belgilangan.
3. **`statistika.md` da «Arizaga yozilmaydi» jadvali bor** (6 kod). Konsepsiya tekshiruvchisiga shuni ham bering.
4. **Konsepsiyalarning «Mos fondlar» jadvali:** K11 — OPEC «energetika ustuvor, sanasiz» emas, qo'llanmasi 2020-yilgi, bugungi qabul tasdiqlanmagan; K08 — World Summit Awards uchun O'zbekistonda milliy ekspert yo'q, YUNESKO mukofotiga ariza Milliy komissiya yoki YUNESKO hamkori orqali; K02 — Nippon Foundation (59 ball) va Britaniya kengashi DIP (61 ball, sherik sifatida) qo'shilsa bo'ladi; K04 — YI tanlovining 2-loti, faqat sherik sifatida.
5. **`tashkilot/tayyorlik-bahosi.md`, 37-qator:** Tadamonning uch yillik tajriba talabi endi 2024-yilgi tanlov sharti (yozuv qayta yozildi).
6. **YI tanlovi (187607):** yo'riqnoma bu muhitda ham ochilmadi. Tavsiya — yetakchi emas, sherik bo'lish; to'liq ariza o'rniga avval 1–2 betlik inglizcha hamkorlik bayoni yetadi.
7. **`holat: yangi` qoldirilgan 4 yozuv:** `mit-solve-global-challenges` (faqat muddat tasdiqlangan), `rotary-global-grants` (shartlari ochilmagan), `britaniya-kengashi-ozbekiston` (matni qayta yozilgan, boshqa tekshiruvchi kerak), `ozbekiston-ozarbayjon-qoshma-grant-tanlovi` (rasmiy manba topilmagan; ngo.gov.uz brauzerda qaralsin).
