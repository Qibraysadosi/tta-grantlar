# Ish taqsimoti (ikki ishchi bir vaqtda ishlaganda)

Ikki sessiya bitta faylni ikki marta yozib qo'ymasligi uchun. Har kim faqat o'z bo'limini yangilaydi; boshqaning fayliga tegmaydi.

## asosiy

- **Oladi:** hamma ochiq bandlar (hozir bitta ishchi ishlayapti). Soatlik ishchi ijarani olsa, quyidagi rejadan davom etadi.
- **Holat:** 2026-12-28 20:30 UTC — egasi «Davom ettir» dedi, muddat 2027-01-05 01:00 UTC gacha uzaytirildi. Baza 152, to'plamlar 29 (hammasi mustaqil baholangan).

### Keyingi sikllar rejasi (bir siklda veb jami 100 dan oshmaydi)

**Tugash nuqtasi (34-qaror):** G8-06, G8-07 va G9-05 tugab, yakuniy tekshiruv o'tsa, egasiga «TAYYOR» deb yoziladi va ish to'xtaydi. Shungacha chatga qisqa xabar.

1. **Yangi ochilgan tanlovlar skaneri** (har ikkinchi siklda, asosiy ishchi, 10–12 qidiruv): O'zbekiston, Markaziy Osiyo, kasbiy ta'lim, nogironlik, ayollar, yoshlar bo'yicha 2027-yil yanvar–may muddatlari. Topilgani `imkoniyatlar/` ga, egasiga foydalisi `HOLAT.md` ga.
2. **Birinchi tekshiruv:** 21-siklda yozilgan 26 yozuv (`birinchi_tekshiruv` maydoni yo'q) va eski 4 tasi: rotary-global-grants, xmt-ozbekiston-hamkorlar, yevropa-birdamlik-korpusi, hamdan-bin-rashid-talim-mukofotlari. Topshiriq — `shablonlar/topshiriqlar/fond-tekshiruvchi-tuzatuvchi.md`: har yozuvga bitta so'rov. 29-dekabrda yozilganlari yordamchida to'g'ridan-to'g'ri ochiladi; 22-dekabrdagilari ruxsat so'raydi, ularni asosiy ishchi qidiruv orqali tekshiradi.
3. **Baza: 363 yozuv.** Maqsad — 500 (TZ 6.9), nomzodlar `holat/nomzodlar.csv` da (214 tasi navbatda). Qolganlari asosan past ustuvor yoki sayti ochilmaydi: bir siklda 15–20 yozuvdan ortiq vaqt sarflanmaydi. Usul: yordamchiga nomzod nomi (havolasiz) beriladi, faqat qidiruv natijasida chiqqan havola ochiladi. **Dars:** yoddan yozilgan havola yordamchini ruxsat kutishda to'xtatadi. Yordamchi qidiruvida faqat sarlavha chiqadi, asosiy ishchida sahifa matni ham keladi.
4. **G3 yopilgan edi,** 21-siklda yangi yozuvlar yuqoriga chiqdi: hozir eng yuqori 100 likdan 93 tasi ikki marta tekshirilgan. Avval shu beshtasi: xotin-qizlar-markazlari-granti-650, oquv-markazlari-uyushmasi-pq-148, orol-boyi-inson-xavfsizligi-jamgarmasi, uzum-taraqqiyot-dasturi-hamkorligi, korrupsiyaga-qarshi-nnt-grantlari. Ochilmagan ikkitasi: bepul-oqitadigan-markazlarga-yengilliklar (president.uz), energetika-vazirligi-nnt-buyurtmasi (gov.uz).
5. **G9 — ikkinchi o'ttizlik:** 21-siklda uchta yangi to'plam yozildi (Yashil tashabbuslar, UNOPS, Ta'lim va ilm-fan vazirligi). Keyingilari: bepul xalqaro o'quv dasturlari (avval Cisco, IBM, Oracle, HP LIFE qo'shilish sahifalari ochilsin), Madaniyat vazirligi granti (65 ball; nizom tasdiqlanganmi, avval shu tekshirilsin), volontyorlik jamg'armasi (66; tartibi chiqsa), Zero Project (69; may–iyun), MIT Solve (67). Tartib: brief → yozuvchi → baho → tuzatish → baho → tuzatish. Yangi to'plam `arizalar/royxat.csv` ga qator bilan qo'shiladi, keyin `python3 tools/arizalar.py`.
6. **Bo'sh joylar ro'yxati** (`holat/bosh-joylar.csv`, `tashkilot/toldirish-varagi.md`) 30 to'plam uchun tuzilgan: to'rtta yangi to'plamning bo'sh joylari kodlansin.
7. **Veb qoldiqlar:** 598-son qaror startap tanlovlarini (303-son) o'zgartirganmi; PQ-49 ning 11-ilovasi (vaucher qaroriga o'zgarish bormi) va o'qituvchi malakasi bosqichlari; ngo.gov.uz dagi 15/22, 15/10, 15/28 buyurtmalar g'olibi (G6-25); 117-son qaror (K01, 30⁵-band); Latviya nizomi va ilovalari (4-yanvargacha); yevro kursi va pandus narxi `shablonlar/narxlar.md` ga; SDG bandlari matni (WSIS).
8. **Yakunda:** egasi 29 ta aniq sonni bersa, `python3 tools/aniqlash.py --almashtir`, keyin qayta baho.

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
