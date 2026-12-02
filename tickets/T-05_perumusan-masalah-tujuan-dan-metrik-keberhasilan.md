> Kembali ke [indeks ticket](README.md).
> Pemilik: **Abdul Hafidz**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-05 — Perumusan masalah, tujuan, dan metrik keberhasilan

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-04 selesai |
| **Estimasi** | 60 menit |

**Tujuan:** menetapkan masalah dan ukuran keberhasilan **sebelum** melihat hasil model.

**Langkah:**
1. Tulis `docs/proposal/01_masalah.md` berisi: latar belakang, rumusan masalah, siapa yang
   membutuhkan, tujuan (4 poin), metrik keberhasilan, non-goals, dan ruang lingkup.
2. Metrik wajib: ROC-AUC dan F1 kelas podium lebih baik dari Dummy dan sebanding/lebih baik
   dari Logistic Regression, tanpa kebocoran, reproducible.
3. Tulis batasan: era 2014–2020, data uji 2019–2020, fitur yang tersedia sebelum balapan.

**Output:**
- `docs/proposal/01_masalah.md`.
- `progress/T-05_rumusan-masalah.md`.

**DoD:**
- [ ] Metrik ditetapkan sebelum eksperimen dan tidak diubah setelah melihat hasil.
- [ ] Ada kalimat eksplisit "yang tidak termasuk ruang lingkup".
- [ ] Rumusan masalah bisa dijawab dengan angka (bukan pertanyaan filosofis).

**File yang boleh diubah:** `docs/proposal/01_masalah.md`.
