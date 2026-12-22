# Shablon: qisqa fond yozuvi (mos emas yoki yopiq)

Dastur yopilgan, to'xtatilgan, O'zbekistonda ishlamaydigan yoki mahalliy NNT ariza bera olmaydigan bo'lsa — shu qisqa yozuv yetadi. Shuningdek: qarz (kredit) va investitsiya; jismoniy shaxslar uchun stipendiya yoki grant; faqat davlat organi yoki faqat biznes uchun dastur; birorta yo'nalishimizga to'g'ri kelmaydigan dastur. Bular chuqur o'rganilmaydi. Maqsad: keyin qayta tekshirilmasligi.

````markdown
---
nomi: "Dastur nomi (o'zbekcha)"
nomi_asl: "Original name"
toifa: F04
turi: grant
mamlakat: "…"
sayt: "https://…"
geografiya_mos: yoq            # ha | yoq | noaniq
ariza_beruvchi_mos: yoq        # ha | sherik-bilan | yoq | noaniq
muddat_turi: yopiq             # doimiy | yillik | bir-martalik | yopiq | noaniq
manbalar:
  - "https://…"
tekshirilgan: 2026-12-22
ishonch: yuqori                # yuqori | orta | past
holat: mos-emas                # mos-emas | yopiq
qayta_korish: null             # YYYY-MM yoki null: qachon yana qarash mantiqli
---

## Qisqacha
Bu nima dastur (1 gap). Nega mos emas yoki yopiq — aniq sabab va qaysi rasmiy sahifada ko'rilgani (1–2 gap). Vaziyat o'zgarsa nima ochilishi mumkin (1 gap, bo'lsa).
````

`mos-emas` faqat rasmiy manbada sabab ko'rilganda qo'yiladi. Sabab taxmin bo'lsa — to'liq yozuv yoziladi, `noaniq` va `ishonch: past` bilan.
