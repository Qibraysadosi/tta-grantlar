# Ish taqsimoti (ikki ishchi bir vaqtda ishlaganda)

Ikki sessiya bitta faylni ikki marta yozib qo'ymasligi uchun. Har kim faqat o'z bo'limini yangilaydi; boshqaning fayliga tegmaydi.

## asosiy

- **Oladi:** hamma ochiq bandlar (hozir bitta ishchi ishlayapti). Soatlik ishchi ijarani olsa, quyidagi rejadan davom etadi.
- **Holat:** 2026-12-28 20:30 UTC — egasi «Davom ettir» dedi, muddat 2027-01-05 01:00 UTC gacha uzaytirildi. Baza 152, to'plamlar 29 (hammasi mustaqil baholangan).

### Keyingi sikllar rejasi (bir siklda veb jami 100 dan oshmaydi)

1. **Fondlar bazasi: 337, G2 yopildi** (har toifada kamida 30 ta). Keyingi maqsad — TZ 6.9: 500 ta; nomzodlar `holat/nomzodlar.csv` da (234 tasi navbatda; avval F01 dagi 36 tasi va 1-darajalilari). Eng foydali izlar: PF-87 (2022) — qishloq ayollarini kasbga o'qitish loyihalariga nodavlat tashkilotlarga 7 000 BHMgacha grant, amaldami; PQ-49 (2026), 33-band — reyestrdagi oilalar farzandlarini bepul o'qitish, markazlar qanday tanlanadi; Shveytsariyaning SKILL UP loyihasi; AQSh elchixonasining 2026–27-yilgi fuqarolik jamiyati tanlovi. Usul: yordamchiga 8–10 nomzod nomi (havolasiz) beriladi; bitta WebSearch bilan ikki nomzod topiladi, faqat natijada chiqqan havola ochiladi (14 so'rovdan 6–7 yozuv). **Dars (13-sikl):** yoddan yozilgan havola yordamchini ruxsat kutishda to'xtatib qo'yadi, yettita yordamchi shunday to'xtagan. Topshiriq — `shablonlar/topshiriqlar/tadqiqotchi.md`.
2. **Birinchi tekshiruv: 337 dan 333 tasi tugadi** (qoldi: rotary-global-grants, xmt-ozbekiston-hamkorlar, yevropa-birdamlik-korpusi, hamdan-bin-rashid-talim-mukofotlari). Usul, yangi yozuvlar uchun: `birinchi_tekshiruv` maydoni yo'q hamma yozuv, avval bali yuqorilari. Topshiriq — `shablonlar/topshiriqlar/fond-tekshiruvchi-tuzatuvchi.md`: har yordamchiga 13 yozuv, har biriga bitta so'rov, birin-ketin. **Dars (14-sikl):** 22-dekabrda yozilgan 21 yozuvning havolasi yordamchini ruxsat kutishda to'xtatadi (sessiya ularni «ko'rmagan»): ularni asosiy ishchi qidiruv orqali tekshiradi. 29-dekabrda yozilganlari to'g'ridan-to'g'ri ochiladi. Yordamchi «tasdiq» degan yozuvga holatni boshqaruvchi qo'yadi; «chala» — keyingi siklda qayta. Yordamchida «kengaytirilgan» qidiruv ham faqat sarlavha beradi (16-siklda sinaldi); asosiy ishchida esa sahifa matni ham keladi.
3. **G3 yopildi:** eng yuqori 100 likdan 98 tasi ikki marta tekshirilgan. Ochilmagan ikkitasi: bepul-oqitadigan-markazlarga-yengilliklar (president.uz, bulutli brauzerda ham 403), energetika-vazirligi-nnt-buyurtmasi (gov.uz). Yangi yozuvlar yuqoriga chiqsa, ikkinchi tekshiruv — `shablonlar/topshiriqlar/ikkinchi-tekshiruvchi.md`.
4. **G6 yozib bo'lindi (30/30).** Oxirgisi — UNESCO-UNEVOC mukofoti, 54 ball: bir yil sharti va natija tasdiqlanmasa, topshirilmaydi. Yangi to'plam qo'shilsa, `arizalar/royxat.csv` ga qator yozib, `python3 tools/arizalar.py` ishga tushiriladi.
5. **G9 — ikkinchi o'ttizlik:** navbatdagi nomzodlar: UNOPS mini-grantlari (K06, 74 ball; chaqiriq hujjati topilsin), Zero Project (69), oliy ta'lim vazirligi buyurtmasi (66), volontyorlik jamg'armasi (66), «Yashil tashabbuslar» (63), Youth4Climate (64), Britaniya kengashi (61), bepul o'quv dasturlari to'plami (HP LIFE, Cisco, IBM SkillsBuild, Oracle). Tartib: brief → yozuvchi → baho → tuzatish → baho.
6. **G8-05 — ko'rsatkichlar banki:** asosiy ishchi SDG 4.3, 4.4, 8.3, 8.5, 8.6 ko'rsatkichlari, UNDP dasturi (2.3.2, 2.4.1), Yevropa Ittifoqi va Shveytsariya ko'rsatkichlarining rasmiy ta'rifini qidiruvda topadi, yordamchi 12 konsepsiyaga taqsimlaydi.
7. **Veb qoldiqlar:** ngo.gov.uz dagi 15/22, 15/10, 15/28 buyurtmalarning g'olibi va natija talabi (G6-25); 117-son qaror va jamg'arma tasnifi (K01, 30⁵-band); Latviya nizomi, savol-javobi, 1.1- va 1.7-ilovalari, 2026-yil g'oliblari (4-yanvargacha); yevro kursi va pandus narxi `shablonlar/narxlar.md` ga; SDG 8.5, 10.2, 17.17, 4.4 bandlari matni (WSIS).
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
