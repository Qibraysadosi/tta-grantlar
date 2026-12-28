# Umumiy topshiriq: to'plamni mustaqil baho bo'yicha tuzatish

Mustaqil baholovchi arizalar/<papka>/tekshiruv.json ga 12 tagacha kamchilik yozgan, har birida qo'yishga tayyor matn bor. Vazifa: HAMMASINI tuzat.

1. tekshiruv.json ni to'liq o'qi. Tayyor matnni o'z joyiga qo'y, lekin ko'r-ko'rona emas: gap tashkilot/faktlar.yaml ga, fond shartiga va qolgan fayllarga mos kelsin. Rozi bo'lmagan joyingni o'zgartirma, sababini menga yoz.
2. Majburiy tekshiruvlardan («faktlar», «statistika», «byudjet_belgisi», «shakl») yiqilgani bo'lsa — birinchi navbatda shuni tuzat.
3. Hali qilinmagan ish hozirgi zamonda, bo'lib turgandek yozilmasin. Tashkilot haqida yangi fakt qo'shma: noma'lum narsa — [EGASI TO'LDIRADI: aniq nima]. Baholovchi «tekshirilmagan, xotiramdan» degan narsani matnga kiritma.
4. Raqam o'zgarsa — hamma faylda (00, 02–08, 10 va csv) grep bilan topib yangila; arifmetikani skript bilan tekshir; md va csv bir xil bo'lsin. Belgi, so'z yoki sahifa chegarasi bo'lsa — skript bilan qayta sana.
5. 00-xulosa-uz.md: baho qatoriga «birinchi baho: N ball; matn tuzatildi; egasi ma'lumoti to'ldirilsa ≈ M ball (baholovchi hisobi)» deb yoz (N va M — tekshiruv.json dan); «Sizdan kerak» qismi eng ko'p ball qo'shadigan 5–8 narsani, qaysi faylning qaysi joyiga yozilishi bilan aytsin; «Zaif joylari» ochiq bo'lsin. Hajmi 300 so'zdan oshmasin.
6. tekshiruv.json ga TEGMA. Boshqa papkalarga tegma. Internetdan foydalanma (veb: 0). Git commit va push qilma. Hech kimga yozma. Tuzatishlarni bitta-ikkita skript bilan qil: jami vosita chaqiruvi 20 tadan oshmasin.
7. Oxirida: python3 tools/tekshir.py --fayl arizalar/<papka>

QAYTAR (8 qatordan oshmasin): tuzatilgan kamchiliklar soni; tuzatilmagani va sababi; o'zgargan asosiy raqamlar (summa, qamrov); tekshir.py natijasi.
