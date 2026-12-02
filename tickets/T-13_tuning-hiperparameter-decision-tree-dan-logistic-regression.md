> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-13 — Tuning hiperparameter Decision Tree dan Logistic Regression

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-12 selesai |
| **Estimasi** | 3–4 jam |

**Tujuan:** memilih hiperparameter secara sistematis hanya dengan data latih.

**Langkah:**
1. Jalankan `GridSearchCV` Decision Tree dengan ruang pencarian Bab 10.1:
   `max_depth` 7 nilai, `min_samples_leaf` 5 nilai, `criterion` 2, `ccp_alpha` 3
   (210 kombinasi), `scoring="roc_auc"`, `cv=TimeSeriesSplit(4)`, `n_jobs=2`.
2. Jalankan `GridSearchCV` Logistic Regression untuk `C` (5 nilai).
3. Simpan `reports/tables/gridsearch_top10.csv` dan `reports/tables/gridsearch_lr.csv`.
4. Buat kurva validasi `max_depth` (1–20) → `reports/figures/validation_curve_max_depth.png`.
5. Tulis `docs/tuning.md`: ruang pencarian, skema CV, top 5, parameter terbaik, dan
   interpretasi overfitting.
6. Simpan estimator terbaik dengan `joblib` ke `models/best_dt.joblib` dan
   `models/best_lr.joblib` (tidak di-commit).

**Output:**
- `reports/tables/gridsearch_top10.csv`, `reports/tables/gridsearch_lr.csv`.
- `reports/figures/validation_curve_max_depth.png`.
- `docs/tuning.md`.
- `progress/T-13_tuning.md`.

**DoD:**
- [ ] Semua pencarian hanya memakai `X_train, y_train`.
- [ ] Ruang pencarian dan jumlah kombinasi tertulis.
- [ ] Top 5 + mean/std skor ada di dokumen.
- [ ] Kurva validasi dibuat dan diinterpretasi (latih naik, validasi bisa turun).
- [ ] Run ulang menghasilkan parameter terbaik yang sama.

**File yang boleh diubah:** `notebooks/03_modeling_evaluation.ipynb`,
`reports/tables/gridsearch_*`, `reports/figures/validation_curve_max_depth.png`,
`docs/tuning.md`, `models/*.joblib`.
