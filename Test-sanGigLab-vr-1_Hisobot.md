# Test-sanGigLab-vr-1 — hisobot

Skill: `topic-test-xlsx` (+ `test-question-writing`). Manba: `Mavzu-sanGigLab-vr-1.zip` (148 mavzu). Shablon: skilldagi `shablon.xlsx` (4 javobli).

1. **Fayllar va savollar:** 148 ta `NNN.xlsx`, jami 1573 savol (har mavzuda 10–11). Har savolda 4 variant (1 to'g'ri, 3 xato), `Comment` ustunida iqtibos.
2. **Javob harflari (A/B/C/D):** 391 / 393 / 394 / 395.
3. **To'g'ri javob >10% uzun:** 63 savol (4,0%); 30% dan uzun — yo'q (QA xato: 0).
4. **QA:** `build_tests.js` qat'iy rejim — 0 xato; jszip bilan qayta o'qildi: 148 fayl, 1573 savol, kirill aralashmasi 0.
5. **Tekshirilmagan / qo'lda ko'rilishi kerak:**
   - Ba'zi xato variantlarda mavzu matnida bo'lmagan raqam bor (8 ta o'rin): 019 S2, 045 S11, 053 S8, 075 S7, 109 S1, 144 S10 (3 ta). Bular xato javoblar; to'g'ri javobga tegishli emas, lekin mutaxassis ko'rib chiqishi tavsiya etiladi.
   - Mantiqiy tekshiruv (2a-band: variant savolga bog'liqligi) avtomatik emas; agentlar o'zlari tekshirgan.
   - Tibbiy/me'yoriy qiymatlar (dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
6. Savollarni 30 ta subagent (5 mavzudan) yozdi; hisobotlar bosh sessiyada tekshirildi.
