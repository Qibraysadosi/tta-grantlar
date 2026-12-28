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

## Ish tartibi

1. Yozuvchi subagent faylni yozadi (`holat: yangi`).
2. Boshqa subagent tekshiradi va farqlarni qaytaradi; faylni o'zgartirmaydi.
3. Yozuvchi (yoki alohida tuzatuvchi) farqlarni tuzatadi.
4. Ariza beruvchi, geografiya, muddat yoki hajm o'zgargan, yoki «qayta yozish kerak» deb topilgan natija tekshiruvchiga qayta beriladi; ikki marta o'tmasa — band `- [!]`.
5. Boshqaruvchi `python3 tools/tekshir.py` ni ishga tushiradi, holatni o'zgartiradi, commit va push qiladi.

Bir siklda (bitta turn yoki bitta soatlik sessiya) veb-so'rovlar soni cheklangan: qidiruv va sahifa ochish, hamma subagentlar bilan birga, ko'pi bilan 100 ta. Shuning uchun har subagentga aniq chegara beriladi va toifa bir necha siklga bo'linadi.
