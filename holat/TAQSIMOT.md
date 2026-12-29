# Ish taqsimoti (ikki ishchi bir vaqtda ishlaganda)

Ikki sessiya bitta faylni ikki marta yozib qo'ymasligi uchun. Har kim faqat o'z bo'limini yangilaydi; boshqaning fayliga tegmaydi.

## asosiy

- **Oladi:** hamma ochiq bandlar (hozir bitta ishchi ishlayapti). Soatlik ishchi ijarani olsa, quyidagi rejadan davom etadi.
- **Holat:** 2026-12-28 20:30 UTC — egasi «Davom ettir» dedi, muddat 2027-01-05 01:00 UTC gacha uzaytirildi. Baza 382, to'plamlar 36 (hammasi mustaqil baholangan).

### Keyingi sikllar rejasi (bir siklda veb jami 100 dan oshmaydi)

**Tugash nuqtasi (34-qaror):** G8-06, G8-07 va G9-05 tugab, yakuniy tekshiruv o'tsa, egasiga «TAYYOR» deb yoziladi va ish to'xtaydi. Shungacha chatga qisqa xabar.

1. **Baza 382 → 500 (G8-06).** Nomzodlar: `holat/nomzodlar.csv`, 313 tasi navbatda, 118 tasi 22-siklda nomi bo'yicha qo'shilgan. 23-sikl uchun yetti guruh (har biriga 11 so'rov, topshiriq `shablonlar/topshiriqlar/tadqiqotchi.md`, havolasiz, bitta qidiruv — ikki nomzod):
   - A: F03-52, F03-53, F03-57, F03-54, F04-56, F04-57, F04-58, F04-59, F04-63, F02-54, F02-55
   - B: F07-64, F07-65, F07-66, F07-70, F07-71, F07-69, F07-72, F07-73, F07-78, F07-79, F07-80
   - C: F07-63, F07-67, F07-68, F07-77, F07-75, F07-76, F07-88, F07-85, F07-92, F07-74, F07-84
   - D: F08-60, F08-61, F08-62, F08-63, F08-64, F08-65, F08-66, F08-67, F08-68, F08-69, F08-70
   - E: F08-71, F08-72, F08-73, F08-74, F08-75, F08-76, F08-22, F08-25, F08-54, F08-51, F08-33
   - F: F09-47, F09-48, F09-49, F09-50, F09-51, F09-52, F09-53, F09-54, F09-55, F09-56, F09-57
   - G: F10-46, F10-47, F10-48, F10-49, F10-50, F10-51, F11-52, F11-53, F11-56, F09-33, F09-29
   **Dars:** yoddan yozilgan havola yordamchini ruxsat kutishda to'xtatadi: unga faqat nom beriladi. Yordamchi qidiruvida faqat sarlavha chiqadi, asosiy ishchida sahifa matni ham keladi.
2. **Birinchi tekshiruv:** `birinchi_tekshiruv` maydoni yo'q yozuvlar (15 ta: 22-siklda yozilgan 13 tasi, rotary-global-grants, startaplar-makoni-land-of-startups). 29-dekabrda yozilganlari yordamchida to'g'ridan-to'g'ri ochiladi.
3. **Ikkinchi tekshiruv:** eng yuqori 100 likda 10 tasi bir marta tekshirilgan: xotin-qizlar-markazlari-granti-650, miro-nonprofit, oquv-markazlari-uyushmasi-pq-148, orol-boyi-inson-xavfsizligi-jamgarmasi, uzum-taraqqiyot-dasturi-hamkorligi, airtable-nonprofit, shveytsariya-skill-up, korrupsiyaga-qarshi-nnt-grantlari; ikkitasi ochilmaydi (president.uz, gov.uz).
4. **G8-07, qayta tekshiruv:** oxirgi marta 22-dekabrda ko'rilgan 65 ga yaqin yozuv qoldi (39 tasi amalda, qolgani mos emas yoki yopiq). Ularning havolasi yordamchida ruxsat so'raydi: asosiy ishchi qidiruv orqali ko'radi yoki yordamchi avval qidirib, keyin ochadi.
5. **Yangi ochilgan tanlovlar skaneri** har ikkinchi siklda (keyingisi — 24-sikl): 2027-yil yanvar–may muddatlari.
6. **Veb qoldiqlar:** Madaniyat vazirligi grant nizomining to'liq matni (ro'yxat raqami 3972); 598-son qaror startap tanlovlarini (303-son) o'zgartirganmi; PQ-49 ning 11-ilovasi va o'qituvchi malakasi bosqichlari; ngo.gov.uz dagi 15/22, 15/10, 15/28 buyurtmalar g'olibi (G6-25); 117-son qaror (K01, 30⁵-band); Latviya nizomi va ilovalari (4-yanvargacha); yevro kursi va pandus narxi `shablonlar/narxlar.md` ga; SDG bandlari matni (WSIS).
7. **Yakuniy tekshiruv** (G8-06, G8-07 tugagach): `tools/tekshir.py --indeks` 0 xato; hisobotlardagi sonlar bazaga mosligi; maxfiy ma'lumot yo'qligi; egasi ko'zi bilan mustaqil o'quvchi; HOLAT.md da yakuniy hisobot; «TAYYOR» xabari.
8. **Egasi javob bersa** — birinchi navbatda o'sha. 29 ta aniq son kelsa: `python3 tools/aniqlash.py --almashtir`, keyin qayta baho.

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
