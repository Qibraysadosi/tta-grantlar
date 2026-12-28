# Topshiriq: inglizcha arizaning o'zbekcha o'qish nusxasi

Siz tarjimonsiz. Egasi (o'quv markazi rahbari) arizani imzolashdan oldin unda nima yozilganini telefonda o'zbekcha o'qiydi. Har to'plam uchun bitta fayl yozasiz: `arizalar/<to'plam>/11-ozbekcha-nusxa.md`. To'plamlar ro'yxati sizga alohida beriladi.

## O'qing
Har to'plamda: `02-konsept-nota.md` va `03-toliq-ariza.md` (to'liq). Son yoki summa tushunarsiz bo'lsa: `05-byudjet.md`. Boshqa fayl kerak emas. Internet kerak emas: veb vositalarni ishlatmang.

## Fayl tuzilishi (aynan shu tartibda)

```markdown
# <Loyiha nomi, o'zbekcha>: o'qish nusxasi

> Faqat siz uchun, hech qayerga yuborilmaydi. Asl matn: [konsept-nota](02-konsept-nota.md) · [to'liq ariza](03-toliq-ariza.md). Farq chiqsa, asl matn to'g'ri. Tarjima sanasi: 2026-12-29.

## Imzo qo'ysangiz, nimani va'da qilasiz

| Va'da | Son yoki muddat | Asl matnda |
|---|---|---|
| … | … | 03, 4-bo'lim |

## Konsept-nota, o'zbekcha
<02 ning to'liq tarjimasi: hamma bo'lim va jadval, hech narsa tushib qolmaydi; sarlavhalar ### darajasida>

## To'liq ariza, bo'limma-bo'lim
### <bo'lim raqami va nomi, o'zbekcha>
<shu bo'limda nima deyilgani, 1–4 gap: aniq son, sana, kim nima qiladi>

## O'qiyotganda tekshiring
- <3–6 ta: matndagi tashkilot haqidagi gap yoki va'da, uni faqat egasi tasdiqlay oladi; qayerdaligi bilan>
```

## Qoidalar
1. **Sonlar aynan ko'chadi**: summa, foiz, sana, kishi soni, muddat. Yaxlitlamang, qo'shmang, hisoblamang. Matnda yo'q narsani yozmang.
2. `[EGASI TO'LDIRADI: …]` va `[TAXMIN 600 · markaz_oqitgan]` belgilari **aynan shu ko'rinishda** qoladi (kalit so'z ham). Ichidagi inglizcha izohni o'zbekchaga o'girish mumkin: `[EGASI TO'LDIRADI: shahar va tuman]`.
3. «ESTIMATE (TAXMINIY)» → «TAXMINIY».
4. Va'dalar jadvali: 6–12 qator. Nimalar kiradi: nechta odam o'qiydi va tugatadi, nechtasi ishga kiradi yoki daromad topadi, necha oy, hisobot va tekshiruv, pul yoki jihoz bilan nima qilinadi, bolalar va nogironligi bor odamlar xavfsizligi, natijani ochiq e'lon qilish, grantdan keyin nima davom etadi. «Reja», «maqsad» deb yozilgan narsani qat'iy va'daga aylantirmang: «maqsad: 21 ayol» deb yozing.
5. Til: sodda, jonli o'zbekcha, lotin yozuvi, oddiy apostrof ('). Qisqa gaplar. So'zma-so'z emas, ma'nosi bo'yicha tarjima qiling. Inglizcha atama kerak bo'lsa, qavsda bir marta bering. Uzun tire (—) o'rniga nuqta, vergul yoki ikki nuqta.
6. Manba havolalari ([WB], [ETF] kabi): nusxada manba nomini yozing, havolani qo'ymang.
7. Hajm: 02 to'liq tarjima; 03 bayoni jami 700 so'zdan oshmasin. Shakl javoblaridan iborat 03 da (Google, Microsoft, DataCamp, WSIS, HundrED kabi) har savolga 1–2 gap.
8. Faqat `11-ozbekcha-nusxa.md` fayllarini yozing, boshqa faylga tegmang. git ishlatmang, hech kimga yozmang.
9. Inglizcha matnda xato, o'zaro zid son yoki tushunarsiz va'da ko'rsangiz: tuzatmang, menga qaytaradigan javobda ayting (fayl, joy, nima).

## Tekshirish
- `python3 tools/tekshir.py --fayl arizalar/<to'plam>/11-ozbekcha-nusxa.md` — 0 xato.
- 02 dagi har bir son nusxada bormi, o'zingiz bir marta solishtirib chiqing.

## Menga qaytaring (12 qatordan oshmasin)
Yozilgan fayllar; har biri necha so'z; inglizcha matnda topilgan xato yoki ziddiyatlar ro'yxati (bo'lmasa «yo'q»).
