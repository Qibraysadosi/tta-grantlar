# Subagent topshiriqlari

Boshqaruvchi `<…>` joylarni to'ldirib, matnni subagentga to'liq beradi: subagent `TZ.md` ni ko'rmaydi.

| Fayl | Kim uchun |
|---|---|
| [tadqiqotchi.md](tadqiqotchi.md) | fondlarni o'rganib, yozuv yozadi (G2); namuna: `jamoat-fondi-davlat-granti`, `jamoat-fondi-ijtimoiy-buyurtma` |
| [fond-tekshiruvchi.md](fond-tekshiruvchi.md) | yozuvlarni mustaqil tekshiradi (birinchi va ikkinchi tekshiruv) |
| [fond-tekshiruvchi-tuzatuvchi.md](fond-tekshiruvchi-tuzatuvchi.md) | yozuvni mustaqil tekshirib, xatosini shu yerda tuzatadi (12-sikldan keyingi katta to'lqin uchun: bitta yozuvga bitta so'rov); holatni boshqaruvchi qo'yadi |
| [tanlov-qidiruvchi.md](tanlov-qidiruvchi.md) | joriy ochiq tanlovlarni topadi (G3-02) |
| [konsepsiya-yozuvchi.md](konsepsiya-yozuvchi.md) | loyiha konsepsiyasini yozadi (G4) |
| [hujjat-tekshiruvchi.md](hujjat-tekshiruvchi.md) | konsepsiya, siyosat, profil, huquqiy yo'riqnomani tekshiradi |
| [ariza-yozuvchi.md](ariza-yozuvchi.md) | ariza to'plamini yozadi (G6) |
| [donor-baholovchi.md](donor-baholovchi.md) | arizani donor ko'zi bilan baholaydi |
| [baholovchi.md](baholovchi.md) | arizani donor ko'zi bilan baholaydi: to'liq tartib, 1- va 2-urinish (G6, G9) |
| [tuzatuvchi.md](tuzatuvchi.md) | baholovchi topgan kamchiliklarni to'plamda tuzatadi |
| [ozbekcha-nusxa.md](ozbekcha-nusxa.md) | inglizcha arizaning o'zbekcha o'qish nusxasi |
| [ikkinchi-tekshiruvchi.md](ikkinchi-tekshiruvchi.md) | eng yuqori ballli yozuvlarning ikkinchi tekshiruvi (G3-01) |
| [golib-tahlilchi.md](golib-tahlilchi.md) | o'tgan g'oliblarni topadi (G8-01) |
| [donor-strategiyasi.md](donor-strategiyasi.md) | donorning mamlakat strategiyasini o'qiydi (G8-02) |
| [viloyat-granti-yozuvchi.md](viloyat-granti-yozuvchi.md), [viloyat-varianti-yozuvchi.md](viloyat-varianti-yozuvchi.md) | Toshkent viloyati hududiy granti uchun matnlar (G9-01) |

## Ish tartibi

1. Yozuvchi subagent faylni yozadi (`holat: yangi`).
2. Boshqa subagent tekshiradi va farqlarni qaytaradi; faylni o'zgartirmaydi.
3. Yozuvchi (yoki alohida tuzatuvchi) farqlarni tuzatadi.
4. Ariza beruvchi, geografiya, muddat yoki hajm o'zgargan, yoki «qayta yozish kerak» deb topilgan natija tekshiruvchiga qayta beriladi; ikki marta o'tmasa — band `- [!]`.
5. Boshqaruvchi `python3 tools/tekshir.py` ni ishga tushiradi, holatni o'zgartiradi, commit va push qiladi.

Bir siklda (bitta turn yoki bitta soatlik sessiya) veb-so'rovlar soni cheklangan: qidiruv va sahifa ochish, hamma subagentlar bilan birga, ko'pi bilan 100 ta. Shuning uchun har subagentga aniq chegara beriladi va toifa bir necha siklga bo'linadi.
