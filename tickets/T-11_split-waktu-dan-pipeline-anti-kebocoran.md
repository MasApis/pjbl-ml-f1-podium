> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-11 — Split waktu dan pipeline anti-kebocoran

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-10 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** memisahkan data latih/uji secara berurutan waktu dan menyiapkan pipeline yang
hanya fitting pada data latih.

**Langkah:**
1. Buat `src/split.py`: `split_by_year(df)` dan `make_preprocessor(scale: bool)`.
   `make_preprocessor` memuat imputer median, scaler opsional, dan OneHotEncoder
   `handle_unknown="ignore"`.
2. Di `notebooks/02_preprocessing.ipynb`, tambahkan bagian split: latih `year <= 2018`,
   uji `year >= 2019`, dan `assert train["year"].max() < test["year"].min()`.
3. Simpan ringkasan split ke `reports/tables/split_summary.csv` (jumlah baris, proporsi
   podium, rentang tahun).
4. Tulis `docs/skema_validasi.md`: alasan split waktu, skema `TimeSeriesSplit(4)`, dan
   penegasan data uji belum dipakai.
5. Buktikan anti-leakage: fit pipeline hanya pada `X_train`, lalu tampilkan shape hasil
   transformasi latih dan uji.

**Output:**
- `src/split.py`.
- `notebooks/02_preprocessing.ipynb` (bagian split).
- `reports/tables/split_summary.csv`.
- `docs/skema_validasi.md`.
- `progress/T-11_split-validasi.md`.

**DoD:**
- [ ] `assert` split waktu lulus.
- [ ] Pipeline tidak pernah di-`fit` pada data uji (ditunjukkan di notebook).
- [ ] Kategori baru di data uji tidak membuat error.
- [ ] Ringkasan split sama dengan output notebook.

**File yang boleh diubah:** `src/split.py`, `notebooks/02_preprocessing.ipynb`,
`reports/tables/split_summary.csv`, `docs/skema_validasi.md`.
