# Ish taqsimoti (ikki ishchi bir vaqtda ishlaganda)

Ikki sessiya bitta faylni ikki marta yozib qo'ymasligi uchun. Har kim faqat o'z bo'limini yangilaydi; boshqaning fayliga tegmaydi.

## asosiy

- **Oladi:** hamma ochiq bandlar (hozir bitta ishchi ishlayapti). Soatlik ishchi ijarani olsa, quyidagi rejadan davom etadi.
- **Holat:** 2026-12-29 00:45 UTC — 24-sikl tugadi. Muddat 2027-01-05 01:00 UTC. Baza 444, to'plamlar 37 (hammasi mustaqil baholangan, bittasi 75 ball; G9-07 ikkinchi baho kutmoqda).

### Keyingi sikllar rejasi (bir siklda veb jami 100 dan oshmaydi)

**Tugash nuqtasi (34-qaror):** G8-06 va G8-07 tugab, yakuniy tekshiruv o'tsa, egasiga «TAYYOR» deb yoziladi va ish to'xtaydi. Shungacha chatga qisqa xabar.

1. **Baza 444 → 500 (G8-06).** Tayyor guruhlar: [holat/topilmalar/nomzod-saralash-23.md](topilmalar/nomzod-saralash-23.md) — 10 guruh, har birida 11 nomzod, fayl nomi va qidiruv so'zlari bilan. Har siklda 4 yordamchi, har biriga bitta guruh va 12 so'rov (topshiriq `shablonlar/topshiriqlar/tadqiqotchi.md`, havolasiz). 24-siklda 1–4-guruh ko'rildi (22 yozuv; chiqmaganlari `nomzodlar.csv` izohida). 25-sikl: 5–8; 26-sikl: 9–10 va qolganlari.
   **Dars:** yoddan yozilgan havola yordamchini ruxsat kutishda to'xtatadi: unga faqat nom beriladi. Yordamchi qidiruvida faqat sarlavha chiqadi, asosiy ishchida sahifa matni ham keladi. Matnda so'zma-so'z «\\n» qolmasin.
2. **Birinchi tekshiruv:** `birinchi_tekshiruv` maydoni yo'q 28 yozuv (rotary-global-grants va startaplar-makoni sahifasi o'qilmaydi, leopold-bachmann uchun https://lb-foundation.ch/en/funding/funding-criteria) (`/home/claude/ish/navbat_tek.py` yoki yozuvlarni `holat: yangi` bo'yicha qidirish). 29-dekabrda yozilganlari yordamchida to'g'ridan-to'g'ri ochiladi, bittaga bitta so'rov yetadi.
3. **G8-07, qayta tekshiruv:** oxirgi marta 22-dekabrda ko'rilgan 57 yozuv (30 tasi amalda, 27 tasi mos emas yoki yopiq). Havolasi yordamchida ruxsat so'raydi: avval qidirib, keyin ochadi (2 so'rov) yoki asosiy ishchi qidiruv orqali ko'radi (1 so'rov).
4. **Ikkinchi tekshiruv** — ixtiyoriy: eng yuqori 100 likda 80 tasi ikki marta tekshirilgan.
5. **Yangi ochilgan tanlovlar skaneri:** 24-siklda bo'ldi; yana 27-siklda yoki yakuniy tekshiruvda.
6. **Veb qoldiqlar:** Madaniyat vazirligi grant nizomining to'liq matni (ro'yxat raqami 3972); 598-son qaror startap tanlovlarini (303-son) o'zgartirganmi; PQ-49 ning 11-ilovasi va o'qituvchi malakasi bosqichlari; ngo.gov.uz dagi 15/22, 15/10, 15/28 buyurtmalar g'olibi (G6-25); 117-son qaror (K01, 30⁵-band); Latviya nizomi va ilovalari (4-yanvargacha); DataCamp kurslar ro'yxatida sun'iy intellekt bormi; Ijtimoiy himoya davlat jamg'armasi (687-son qaror) byudjetdan tashqari jamg'armami va NNT buyurtmasini to'laydimi, «Inson» markazlari IT buyurtmasining sanasi va g'olibi; yevro kursi va pandus narxi `shablonlar/narxlar.md` ga; SDG bandlari matni (WSIS).
7. **G9-07** (Ijtimoiy himoya agentligi) — ikkinchi baho va oxirgi tuzatish. Ixtiyoriy G9-08: uch qisqa ariza (Django Girls ustaxonasi, Tech To The Rescue loyiha tavsifi, ElevenLabs Impact), yozuvlari tekshirilgan.
8. **Yakuniy tekshiruv** (G8-06, G8-07 tugagach): `tools/tekshir.py --indeks` 0 xato; hisobotlardagi sonlar bazaga mosligi; maxfiy ma'lumot yo'qligi; egasi ko'zi bilan mustaqil o'quvchi; HOLAT.md da yakuniy hisobot; «TAYYOR» xabari.
9. **Egasi javob bersa** — birinchi navbatda o'sha. 29 ta aniq son kelsa: `python3 tools/aniqlash.py --almashtir`, keyin qayta baho.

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
