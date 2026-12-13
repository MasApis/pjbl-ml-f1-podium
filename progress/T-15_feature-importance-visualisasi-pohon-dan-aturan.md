# T-15 — Feature importance, visualisasi pohon, dan aturan

| | |
|---|---|
| Pemilik ticket | Farhan Dwi Saputra |
| Status | review |
| Tanggal draf dibuat | 2026-12-13 |
| Dibuat | Draf dibantu AI atas instruksi Farhan Dwi Saputra; pemilik ticket wajib memeriksa dan memahami sebelum status diubah menjadi selesai |
| Output | reports/tables/feature_importance.csv; reports/figures/pohon_keputusan.png |

## Verifikasi

Output diperiksa terhadap dataset snapshot Kaggle version 10 dan keluaran eksperimen di
`reports/tables/`. Notebook dieksekusi tanpa error. Angka utama Decision Tree pada data uji:
ROC-AUC 0,9287, F1 0,6516, precision 0,5153, recall 0,8860.

## Tindak lanjut manusia

Pemilik ticket membaca/menjalankan ulang output, membetulkan bagian yang belum sesuai,
mengisi logbook perorangan dengan tanggal kegiatan sebenarnya, dan memberi paraf hanya
setelah kegiatan benar-benar dilakukan.
