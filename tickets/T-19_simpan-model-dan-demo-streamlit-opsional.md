> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-19 — Simpan model dan demo Streamlit (opsional)

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-14 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** menyediakan demo model berjalan langsung untuk presentasi.

**Langkah:**
1. Latih ulang model final dan simpan ke `models/decision_tree.joblib`.
2. Simpan daftar opsi tim/sirkuit ke `models/options.csv`.
3. Buat `app/app.py`: slider `grid`, `driver_form`, `constructor_form`, pilihan tim dan
   sirkuit, tombol prediksi, tampilkan peluang podium + disclaimer.
4. Tambahkan `streamlit` dan `joblib` ke `requirements.txt` (sudah ada; pastikan versi).
5. Uji `streamlit run app/app.py` dan catat hasilnya.
6. Tulis `docs/demo.md`: cara menjalankan, contoh input kontras, dan skenario gagal
   (proyektor mati → jalankan notebook).

**Output:**
- `models/decision_tree.joblib`, `models/options.csv` (tidak di-commit).
- `app/app.py`.
- `docs/demo.md`.
- `progress/T-19_demo.md`.

**DoD:**
- [ ] `streamlit run app/app.py` terbuka dan prediksi keluar.
- [ ] Dua contoh input menghasilkan peluang berbeda secara wajar.
- [ ] Ada disclaimer bahwa ini demo edukasi, bukan prediksi resmi.
- [ ] Perintah ada di `docs/demo.md`.

**File yang boleh diubah:** `app/app.py`, `docs/demo.md`, `requirements.txt`,
`models/decision_tree.joblib`, `models/options.csv`.
