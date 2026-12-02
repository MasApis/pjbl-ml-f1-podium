> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-12 — Latih tiga model dan validasi silang awal

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-11 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** melatih Dummy, Logistic Regression, dan Decision Tree, lalu membandingkan awal
tanpa menyentuh data uji.

**Langkah:**
1. Buat `notebooks/03_modeling_evaluation.ipynb` bagian pertama: muat dataset, split, dan
   definisikan tiga pipeline model (`random_state=42`, `class_weight="balanced"` untuk LR
   dan DT).
2. Jalankan `cross_validate` dengan `TimeSeriesSplit(n_splits=4)` dan metrik
   `roc_auc`, `f1`, `recall`, `precision`.
3. Simpan tabel ke `reports/tables/cv_awal.csv`.
4. Tulis `docs/hasil_cv_awal.md`: tabel + catatan bahwa Dummy bisa akurasi tinggi tetapi
   recall podium 0.
5. Jalankan notebook dua kali; pastikan angka sama.

**Output:**
- `notebooks/03_modeling_evaluation.ipynb` (bagian CV).
- `reports/tables/cv_awal.csv`.
- `docs/hasil_cv_awal.md`.
- `progress/T-12_cv-awal.md`.

**DoD:**
- [ ] Tiga model dilatih dan dievaluasi dengan lipatan yang sama.
- [ ] Data uji tidak disentuh (tidak ada `X_test` di bagian ini).
- [ ] Dua kali run menghasilkan angka identik.
- [ ] Tabel di dokumen sama dengan CSV.

**File yang boleh diubah:** `notebooks/03_modeling_evaluation.ipynb`,
`reports/tables/cv_awal.csv`, `docs/hasil_cv_awal.md`.
