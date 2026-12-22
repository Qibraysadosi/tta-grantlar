# Ariza to'plami shabloni

Papka: `arizalar/<fond-qisqa-nomi>/` — nom `fondlar/` dagi fayl nomi bilan bir xil. Fayl nomlari o'zgartirilmaydi.

Eng muhim qoida: **fondning o'z shakli ustun**. `02`–`08` fayllardan qaysi biri uchun fondning o'z shakli bo'lsa (ariza, byudjet, mantiqiy ramka, ish rejasi) — shu shakl bo'limlari va belgi chegaralari aynan takrorlanadi; quyidagi bo'limlar faqat shakl bo'lmagan yoki ko'rinmagan holat uchun.

| Fayl | Til |
|---|---|
| `00-xulosa-uz.md`, `01-talablar.md`, `09-ilovalar-royxati.md` | o'zbek |
| `02` … `08`, `10` | fond tili (shablonda inglizcha sarlavhalar) |
| `05-byudjet.csv` | ustunlar tartibi o'zgarmaydi, nomi — fond tilida |
| `tekshiruv.json` | baholovchi subagent yozadi, ariza yozuvchi emas |

Belgilar: `[EGASI TO'LDIRADI: …]` (ingliz tilidagi faylda ham shu ko'rinishda, izohi inglizcha bo'lishi mumkin), `[TEKSHIRILSIN]`, `TAXMINIY`.

## Pulsiz dasturlar uchun ixcham to'plam

Litsenziya, reklama krediti, bulut krediti kabi pul bermaydigan dasturlarda ham hamma 11 fayl bo'ladi, lekin ish hajmi dasturga mos:

- `03` — shakl savollariga tayyor javoblar (savol → javob; belgi chegarasi ma'lum bo'lsa, yoniga soni yoziladi). Shakl ko'rinmasa, ochiq yo'riqnomadan kutiladigan savollar va «shakl ochilganda solishtiring» degan eslatma;
- `02`, `04`, `06`, `07`, `08` — 5–15 qatordan: dastur so'ramagani birinchi qatorda aytiladi, keyin egasiga foydali eng qisqa mazmun (kimga beriladi, qanday foydalaniladi, nima sanaladi, nima xavf);
- `05` — so'raladigan resurs qiymati va uni ishlatish uchun kerak bo'ladigan o'z vaqti yoki xarajat («TAXMINIY»); pul so'ralmaydi;
- `00`, `01`, `09`, `10` — odatdagidek to'liq.
