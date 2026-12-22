# mavzu-SanGigLab-pom-oliy — yakuniy hisobot

- Manba: SanGigLab-pom-oliy.docx (148 mavzu). Natija: `mavzu-SanGigLab-pom-oliy/001.docx … 148.docx`.
- `check_outputs.py --min 800 --expected 148`: 148 fayl, XATO 0. So'z soni (sarlavha va adabiyotlarsiz): eng kam 802 (51-mavzu), eng ko'p 1571 (143-mavzu), o'rtacha ~1179.
- Sarlavhalardagi imlo tuzatishlari (59 ta): `mavzu-SanGigLab-pom-oliy_build/titles.json` (asl va yangi).
- Mavzu bo'yicha asosiy hujjatlar: `…_build/hujjatlar.md`. Tasdiqlanmagan/topilmagan faktlar: `…_build/tasdiqlanmagan.md`. Spec JSONlar: `…_build/specs/`.
- Repodagi vr-1, vr-II, vr-oliy mavzulari bilan savollar aynan mos kelmadi (o'xshashlik <0,8), shuning uchun matnlar yangidan yozildi.

## Foydalanuvchi qarori talab qiladigan joylar
- 70: qaror qabul qilindi — 5 dBA gacha o'zgarsa «doimiy shovqin», 5 dBA dan ortiq o'zgarsa «doimiy bo'lmagan» (matn shunga moslab qayta yozildi; SanQvaN 0111-26 ning «doimiy bo'lmagan» ta'rifidagi «5 dB(A) dan ortiq bo'lmagan» iborasi ustma-ust tushadi).
- 30: surunkali kasbiy zaharlanish sababini tekshirish muddati bo'yicha amaldagi raqam topilmadi (7 kun — bekor qilingan buyruqdan); matnda raqam yo'q.
- 31: namuna olish muddati aniq topilmadi; GOST 12.1.005-88 qiymatlari berilgan.
- 53: «kolorimetriya» — «kalorimetriya» (energiya sarfi) deb talqin qilindi. 22: «zaharlanish» — fizik ta'sir (katarakta) deb olindi. 75, 76: shoshilinch xabarnoma va tekshiruv muddatlari O'zbekiston hujjatidan topilmadi, raqam yozilmadi.
- Mos sanitariya hujjati topilmagan yoki qisman topilgan mavzular (74, 78, 80, 98, 99, 100, 103, 109, 110, 120, 124, 139, 140, 141, 142, 145, 147, 148 va b.) — tafsilot `hujjatlar.md` va `tasdiqlanmagan.md` da; raqam o'ylab topilmagan.
- Ko'p hujjatlarning kuchdaligi (SanPiN 0294-11, 0342-17, 0324-16, 0350-17 va b.) lex.uz da qayta tekshirilmagan; OCR jadvallari (0102-25, 0063-24, 0026-22, 200-son buyruq 3-ilova) asl matn bilan solishtirish tavsiya etiladi.
- Manbalar zid kelganda yangisi olindi (masalan 126: 0341-16 va 0275-09; 104: SanPiN 0294-11 va qo'llanma; 103: GOST 17.4.4.02).

## Ma'lum kamchilik
- Abzats uzunligi (45–55 so'z) tekshiruv skriptida yo'q. Ayrim mavzularda (13–16, 33–36, 41–44, 53–56, 85–88, 137–140, 141–148 va b.) bir qism abzatslar 26–44 so'z; ba'zilariga umumiy gaplar qo'shilgan. Hajm hamma joyda ≥800.
