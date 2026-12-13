# T-12 — Latih tiga model dan validasi silang awal

| | |
|---|---|
| Pemilik ticket | Muhammad Al Fikri Akbar |
| Status | review |
| Tanggal draf dibuat | 2026-12-13 |
| Dibuat | Draf dibantu AI atas instruksi Farhan Dwi Saputra; pemilik ticket wajib memeriksa dan memahami sebelum status diubah menjadi selesai |
| Output | notebooks/03_modeling_evaluation.ipynb; reports/tables/validasi_silang_awal.csv |

## Verifikasi

Output diperiksa terhadap dataset snapshot Kaggle version 10 dan keluaran eksperimen di
`reports/tables/`. Notebook dieksekusi tanpa error. Angka utama Decision Tree pada data uji:
ROC-AUC 0,9287, F1 0,6516, precision 0,5153, recall 0,8860.

## Tindak lanjut manusia

Pemilik ticket membaca/menjalankan ulang output, membetulkan bagian yang belum sesuai,
mengisi logbook perorangan dengan tanggal kegiatan sebenarnya, dan memberi paraf hanya
setelah kegiatan benar-benar dilakukan.
