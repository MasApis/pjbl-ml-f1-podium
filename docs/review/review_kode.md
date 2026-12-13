# Review Silang Kode dan Reproduksibilitas (Draf)

- `scripts/cek_dataset.py` menghasilkan 2.827 baris, 5 fitur, proporsi podium 0,1464.
- Notebook 01, 02, dan 03 dieksekusi dari awal sampai akhir tanpa error pada 13 Desember 2026.
- `scripts/run_experiment.py` menghasilkan tabel, gambar, model joblib, dan ringkasan JSON yang sama dengan angka laporan.
- Fitur terlarang tidak masuk FEATURES; fitur riwayat memakai shift(1); constructor_form diagregasi per balapan; split berurutan waktu; Pipeline mencegah kebocoran pra-pemrosesan.
- Demo Streamlit memakai `models/decision_tree.joblib` dan `models/options.csv`.
- Yang masih harus dilakukan manusia: menjalankan ulang di laptop anggota, memastikan repositori dapat diakses dosen, dan tidak mengunggah kredensial Kaggle.
