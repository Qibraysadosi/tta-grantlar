# QARORLAR — UZTIRA grant va donorlar

Har bir qaror: sana, nima, kim qaror qildi (egasi yoki taxmin), nega. Yangi qaror pastga qo'shiladi.

1. **2026-12-22 · egasi.** Grantlar faqat UZTIRA assotsiatsiyasi nomidan izlanadi (o'quv muassasalari, boshqa assotsiatsiya va firmalar nomidan emas).
2. **2026-12-22 · taxmin.** Davlat ijtimoiy buyurtmasi («Hamkorlik maydoni») UZTIRA nomidan yutilgan deb olinadi — egasi tasdiqlashi kerak (SAVOLLAR.md, 2-savol).
3. **2026-12-22 · taxmin.** Rais bilan bog'liq o'quv markazlari arizalarda «hamkor ijrochi» sifatida ko'rsatiladi; ularning ishi assotsiatsiyaning o'z ishi deb yozilmaydi.
4. **2026-12-22 · taxmin.** Hech kimga murojaat qilinmaydi, hech qayerda ro'yxatdan o'tilmaydi, hech narsa yuborilmaydi — faqat o'rganish va loyiha yozish.
5. **2026-12-22 · taxmin.** Tashkilot haqida noma'lum narsalar (byudjet, xodimlar, o'qitilganlar soni va boshqalar) to'qilmaydi: `[EGASI TO'LDIRADI]`.
6. **2026-12-22 · egasi.** Repo hozircha ochiq (public). Shaxsiy hujjat va bank rekvizitlari yozilmaydi.
7. **2026-12-22 · ishchi.** Yozuvchi subagent fond yozuviga doim `holat: yangi` qo'yadi; `tekshirildi` va `ikkinchi-tekshiruvdan-otdi` ni faqat mustaqil tekshiruvdan keyin boshqaruvchi qo'yadi, sanasi bilan (`birinchi_tekshiruv`, `ikkinchi_tekshiruv` maydonlari). Nega: qaysi yozuv haqiqatan tekshirilgani ko'rinib tursin. Muqobili: yozuvchining o'zi `tekshirildi` deb qo'yishi — rad etildi, chunki u o'zini o'zi tekshirgan bo'lardi.
8. **2026-12-22 · ishchi.** Moslik bali uchun yagona oraliqlar kiritildi (`shablonlar/moslik-bali.md`), yetti satrli jadval har yozuvda majburiy, yig'indisini skript tekshiradi. Nega: har xil subagent bir xil fondga bir xil ball qo'yishi kerak. Muqobili: erkin baholash — ballar solishtirib bo'lmaydigan chiqardi.
9. **2026-12-22 · ishchi.** Tashkilot byudjeti noma'lum va tajribasi bitta davlat buyurtmasi bo'lgani uchun moslik balida 5–50 ming dollarlik va pulsiz dasturlar yuqori, 500 ming dollardan yuqorisi past baholanadi. Egasi 5- va 9-savollarga javob bersa, qayta hisoblanadi.
10. **2026-12-22 · ishchi.** Bir siklda veb-so'rovlar (qidiruv va sahifa ochish, hamma subagentlar bilan birga) ko'pi bilan 100 ta; birinchi siklda 20 ta. Nega: bu vositalarning bir ishga tushishdagi chegarasi. Shuning uchun fond toifalari bir necha siklga bo'linadi va internet kerak bo'lmagan bandlar (shablonlar, siyosat hujjatlari, profillar) navbatdan oldinroq, parallel olinadi.
11. **2026-12-22 · ishchi.** `tools/tekshir.py` kengaytirildi (eski tekshiruvlar o'zgarmadi): fond yozuvining hamma bo'limi, moslik jadvali, rasmiy bo'lmagan manba, konsepsiya bo'limlari, siyosat hujjatidagi «LOYIHA» belgisi, ariza CSV va xat belgisi, shaxsiy ma'lumotga o'xshash yozuvlar, repo ichidagi buzuq havolalar. `tools/holat.py` qo'shildi: HOLAT.md dagi sonlarni navbatdan sanaydi.
12. **2026-12-22 · ishchi.** Ichki siyosat hujjatlaridagi muddat, chegara va foizlar (masalan, xarid chegaralari) — taklif; qonun raqamlari rasmiy matn ochib ko'rilmaguncha `[TEKSHIRILSIN]` bilan turadi.
