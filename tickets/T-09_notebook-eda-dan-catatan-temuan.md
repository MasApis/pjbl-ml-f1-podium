> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-09 — Notebook EDA dan catatan temuan

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-02, T-03 selesai |
| **Estimasi** | 3–4 jam |

**Tujuan:** memahami data dan menghasilkan temuan yang memengaruhi pra-pemrosesan.

**Langkah:**
1. Buat `notebooks/01_eda.ipynb` dengan urutan: muat data → ukuran/tipe → statistik
   deskriptif → data hilang → distribusi target → podium per `grid` → podium per tim →
   podium per tahun → korelasi numerik → pencilan.
2. Setiap grafik disimpan ke `reports/figures/eda_XX_<nama>.png` dengan judul dan label sumbu.
3. Tulis interpretasi 2–3 kalimat per grafik: apa yang terlihat, kenapa mungkin, dampaknya
   ke pemodelan. Jangan mengarang angka.
4. Tulis `docs/eda_temuan.md`: temuan utama + keputusan pra-pemrosesan yang disarankan
   (misalnya penanganan `grid=0`, imputasi form, class imbalance).

**Output:**
- `notebooks/01_eda.ipynb` (Run All bersih).
- `reports/figures/eda_*.png`.
- `docs/eda_temuan.md`.
- `progress/T-09_eda.md`.

**DoD:**
- [ ] Notebook berjalan dari awal sampai akhir tanpa error.
- [ ] Semua 10 analisis di Bab 6.1 modul tercakup.
- [ ] Setiap grafik punya interpretasi tertulis.
- [ ] Data hilang, pencilan, dan ketidakseimbangan kelas dibahas.
- [ ] Angka di `docs/eda_temuan.md` ada di output notebook.

**File yang boleh diubah:** `notebooks/01_eda.ipynb`, `reports/figures/eda_*`, `docs/eda_temuan.md`.
