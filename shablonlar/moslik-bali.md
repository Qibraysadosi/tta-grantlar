# Moslik bali: yagona o'lchov (0–100)

Mezonlar va eng ko'p ballar — `TZ.md` 3.5-banddan. Quyidagi oraliqlar har xil ishchi bir xil fondga bir xil ball qo'yishi uchun kiritilgan.

Har yozuvning `## UZTIRA uchun` bo'limida shu yetti satrli jadval turadi va «Jami» sarlavhadagi `moslik_bali` ga teng bo'ladi (buni `tools/tekshir.py` tekshiradi).

```markdown
| Mezon | Ball | Dalil |
|---|---|---|
| Mavzu mosligi (30) | 24 | … |
| Ariza beruvchi mosligi (20) | 18 | … |
| Geografiya (15) | 15 | … |
| Grant hajmi (10) | 8 | … |
| Muddat qulayligi (10) | 7 | … |
| Yutish ehtimoli (10) | 5 | … |
| Ariza mehnati (5) | 3 | … |
| **Jami** | **80** | |
```

## Oraliqlar

### 1. Mavzu mosligi — 30

| Ball | Qachon |
|---|---|
| 26–30 | Fondning e'lon qilingan ustuvorliklari `fond.md` dagi `yonalishlar` kalitlaridan kamida ikkitasiga bevosita to'g'ri keladi |
| 18–25 | Bitta mavzuga bevosita to'g'ri keladi |
| 8–17 | Faqat keng ma'noda mos («ta'lim», «taraqqiyot»), yoki biz uchun ikkinchi darajali yo'nalish |
| 0–7 | Deyarli mos emas; birorta yo'nalishga to'g'ri kelmasa — `holat: mos-emas` |

### 2. Ariza beruvchi mosligi — 20

| Ball | Qachon |
|---|---|
| 18–20 | Rasmiy shartda O'zbekistondagi yoki umuman mahalliy NNT ariza bera olishi aniq yozilgan va biz bilgan shartlarga to'g'ri kelamiz |
| 12–17 | «Notijorat tashkilotlar» deb umumiy yozilgan, O'zbekiston uchun cheklov ko'rinmaydi; yoki bitta shart bo'yicha savol bor (tajriba yili, hisobot) |
| 5–11 | Faqat sherik orqali, yoki shart noaniq |
| 0–4 | Ariza bera olmaydi (`holat: mos-emas`) |

### 3. Geografiya — 15

| Ball | Qachon |
|---|---|
| 14–15 | O'zbekiston nomma-nom aytilgan yoki dastur aynan O'zbekistonda ishlaydi |
| 10–13 | Markaziy Osiyo, rivojlanayotgan mamlakatlar yoki butun dunyo; O'zbekistonga cheklov yo'qligi shartdan ko'rinadi |
| 4–9 | Noaniq |
| 0–3 | Kirmaydi (`holat: mos-emas`) |

### 4. Grant hajmi — 10

Tashkilotning byudjeti noma'lum, tajribasi — bitta davlat ijtimoiy buyurtmasi. Shuning uchun kichik va o'rta hajm yuqori baholanadi.

| Ball | Qachon (AQSh dollarida, taxminan) |
|---|---|
| 9–10 | 5 000–50 000, yoki pulsiz resurs (litsenziya, uskuna, bulut xizmati balansi) |
| 6–8 | 50 000–150 000, yoki 5 000 dan kam |
| 5 | Hajm e'lon qilinmagan |
| 5 | Pul bermaydigan mukofot yoki tanilish (faqat sertifikat, nom) |
| 3–4 | 150 000–500 000 |
| 0–2 | 500 000 dan yuqori |

Ball biz so'ray oladigan summaga qo'yiladi:

- fond oralig'i 5 000–50 000 dollar bilan kesishsa — 9–10; kesishmasa — `grant_min` bo'yicha; faqat `grant_max` ma'lum bo'lsa — `grant_max` bo'yicha;
- chegaradagi son yuqori ballga kiradi (50 000 → 9–10);
- kurs hammaga bitta va shu yerda turadi (O'zbekiston Markaziy banki, [cbu.uz](https://cbu.uz/uz/arkhiv-kursov-valyut/json/), 2026-12-22), so'mda:

  | USD | EUR | GBP | CHF | JPY | CAD | AUD | CNY | KRW | TRY | SAR | AED |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 12 071,14 | 12 923,36 | 15 437,78 | 13 930,92 | 74,73 | 8 371,11 | 7 825,72 | 1 800,48 | 9,06 | 234,65 | 3 217,86 | 3 286,63 |

  Ya'ni 5 000–50 000 dollar ≈ 60–604 mln so'm ≈ 4 670–46 700 yevro.

### 5. Muddat qulayligi — 10

| Ball | Qachon |
|---|---|
| 9–10 | Doimiy qabul, yoki muddatga 45 kundan ko'p bor |
| 6–8 | Har yili takrorlanadi, keyingi tur kutilmoqda |
| 3–5 | Muddatga 15–45 kun qolgan, yoki muddat noaniq |
| 0–2 | 15 kundan kam qolgan, yoki joriy tur yopilgan va takrorlanishi noma'lum |

### 6. Yutish ehtimoli — 10

| Ball | Qachon |
|---|---|
| 8–10 | Shart bajarilsa deyarli avtomatik beriladi (masalan, notijorat litsenziya) |
| 5–7 | Mamlakat ichidagi tanlov, katta tajriba yoki audit talab qilinmaydi |
| 3–4 | Mintaqaviy raqobat, yoki 2–3 yillik tajriba va moliyaviy hisobot talabi |
| 0–2 | Jahon miqyosidagi kuchli raqobat, audit yoki katta byudjet talabi |

### 7. Ariza mehnati — 5 (kam mehnat — ko'p ball)

| Ball | Qachon |
|---|---|
| 5 | Onlayn shakl, bir necha soat |
| 3–4 | Qisqa konsept va bir nechta hujjat, 1–2 hafta |
| 1–2 | To'liq ariza, ko'p ilova, bir oygacha |
| 0 | Konsorsium, bir necha oylik tayyorgarlik |

`mehnat_hajmi` maydoni shu mezonga mos bo'lsin: 5–4 ball — `past`, 3–2 — `orta`, 1–0 — `yuqori`.

## Natijani o'qish

| Ball | Ma'nosi |
|---|---|
| 75–100 | Birinchi navbatda ariza tayyorlanadi |
| 60–74 | Yaxshi imkoniyat, navbatda |
| 45–59 | Kuzatib boriladi; tayyorgarlik kerak |
| 0–44 | Hozircha past |

Dalilsiz ball — `ishonch: past`.
