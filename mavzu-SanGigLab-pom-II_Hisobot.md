# mavzu-SanGigLab-pom-II — yakuniy hisobot

- Manba: SanGigLab-pom-II.docx (146 mavzu). Natija: `mavzu-SanGigLab-pom-II/001.docx … 146.docx`.
- `check_outputs.py --min 800 --expected 146`: 146 fayl, XATO 0. So'z soni (sarlavha va adabiyotlarsiz): eng kam 981 (66-mavzu), eng ko'p 1602 (124-mavzu), o'rtacha ~1340.
- Sarlavhalar imlosi tuzatildi: `…_build/titles.json` (asl va yangi). Sarlavhada ma'nosi noaniq qolganlar: 33 («BMlaridagi» — asl shaklda qoldirildi), 52 («Issiqlik saqlash» — kiyim, qurilish to'siqlari va organizm ma'nolarida birga yoritildi), 99 («sanitariya-oqartuv» — gigiyenik o'qitish ma'nosida).
- Aynan bir xil 20 ta mavzu (2, 7, 20, 25, 26, 39, 49, 51, 55, 60, 61, 62, 63, 70, 71, 73, 112, 113, 120, 122) pom-oliy to'plamidan ko'chirildi (faqat raqam/sarlavha almashtirildi); yaqin mavzularda (8, 16, 45, 54, 64, 65–68, 141 va b.) mazmun pom-oliy matnlari asosida savolga moslab qayta yozildi; qolganlari yangidan yozildi.
- Mavzu bo'yicha hujjatlar: `…_build/hujjatlar.md`; tasdiqlanmagan/topilmagan faktlar: `…_build/tasdiqlanmagan.md`; spec JSONlar: `…_build/specs/`.

## Qaror/tekshiruv talab qiladigan joylar
- Mos sanitariya hujjati topilmagan yoki qisman topilgan mavzular (3, 6, 12, 18, 21–23, 38, 41, 56, 59, 66–68, 74, 80, 90, 94–96, 99–101, 104–106, 107–111, 118, 126–128, 133–134, 141–145 va b.): raqam o'ylab topilmagan, tafsilot `hujjatlar.md` / `tasdiqlanmagan.md` da.
- O'zbekiston NRB-2006 (SanPiN 0193-06) kutubxonada yo'q: 42–47, 77–78 mavzularida NRB-99/2009 (Rossiya) ishlatilgan.
- Ko'p hujjatlarning amaldagi tahriri lex.uz da qayta tekshirilmagan; OCR jadvallari (0087-24, 0102-25, 0063-24, 0026-22, 0294-11 va b.) asl matn bilan solishtirish tavsiya etiladi.
- 83: «kasbiy anamnez mehnat daftarchasi asosida tuziladi» degan norma topilmadi; 118: normal sharoit 20 °C (GOST/SanQvaN 0029-22), MU 1401-76 da 0 °C — 20 °C olindi.

## Ma'lum kamchilik
- Abzats uzunligi (45–55 so'z) skriptda tekshirilmaydi; agentlar o'z hisobida tekshirgan, ba'zi abzatslarga uzunlikni to'ldirish uchun qisqa umumiy gaplar qo'shilgan (ayniqsa 54, 56–59, 69–76, 102–111, 114–118, 119–125). Yakuniy tahrir tavsiya etiladi.
