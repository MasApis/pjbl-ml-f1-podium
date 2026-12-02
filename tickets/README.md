# Daftar Ticket — Proyek PjBL ML Prediksi Podium F1

Dokumen aturan ada di [`AGENTS.md`](../AGENTS.md) dan wajib dibaca lebih dulu.
Setiap ticket punya **satu file** di folder ini, diurutkan berdasarkan ID dan fase.

## Cara memakai

1. Buka tabel di bawah, pilih ticket. Baca **seluruh** file ticket, termasuk prasyarat.
2. Cek **Pemilik**. Kalau bukan orang yang kamu wakili, **jangan dikerjakan**
   (`AGENTS.md` Bagian 3).
3. Cek prasyarat di tabel progres [`README.md`](../README.md). Kalau belum `selesai`,
   ticket berstatus `blocked`.
4. Kerjakan hanya **Output** dan penuhi **Definition of Done**.
5. Setiap ticket selesai: tulis `progress/T-XX_<slug>.md`, update baris README, lalu
   commit bahasa Indonesia. Tanpa push.

Setiap ticket otomatis boleh mengubah: `progress/T-XX_<slug>.md`,
`docs/log_ai/<nama yang diwakili>.md` (append-only), dan **satu baris** ticket itu di
`README.md`. File lain hanya yang tercantum di ticket.

Status ticket **tidak** ditulis di sini; status ada di `README.md`.

## Urutan pengerjaan

### Prasyarat (bukan ticket tim)

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-00 | Starter proyek (prasyarat, bukan ticket tim) | AI scaffolder (di luar tim) | — | [T-00](T-00_starter-proyek-prasyarat-bukan-ticket-tim.md) |

### FASE 0 — Persiapan

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-01 | Verifikasi repositori dan lingkungan kerja | Abdul Hafidz | T-00 selesai | [T-01](T-01_verifikasi-repositori-dan-lingkungan-kerja.md) |
| T-02 | Unduh dataset dan tulis sumber data | Azizul Rizki Mahadi | T-01 selesai | [T-02](T-02_unduh-dataset-dan-tulis-sumber-data.md) |
| T-03 | Data dictionary dan angka untuk formulir pendaftaran | Azizul Rizki Mahadi | T-02 selesai | [T-03](T-03_data-dictionary-dan-angka-untuk-formulir-pendaftaran.md) |
| T-04 | Pendaftaran metode dan dataset | Abdul Hafidz | T-03 selesai | [T-04](T-04_pendaftaran-metode-dan-dataset.md) |

### FASE 1 — Proposal dan landasan teori

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-05 | Perumusan masalah, tujuan, dan metrik keberhasilan | Abdul Hafidz | T-04 selesai | [T-05](T-05_perumusan-masalah-tujuan-dan-metrik-keberhasilan.md) |
| T-06 | Draf teori Decision Tree | Muhammad Al Fikri Akbar | T-04 selesai | [T-06](T-06_draf-teori-decision-tree.md) |
| T-07 | Draf teori baseline dan metrik evaluasi | Azizul Rizki Mahadi | T-04 selesai | [T-07](T-07_draf-teori-baseline-dan-metrik-evaluasi.md) |
| T-08 | Rakit proposal 3–5 halaman dan slide singkat | Abdul Hafidz | T-05, T-06, T-07 selesai | [T-08](T-08_rakit-proposal-dan-slide-singkat.md) |

### FASE 2 — Eksplorasi data

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-09 | Notebook EDA dan catatan temuan | Azizul Rizki Mahadi | T-02, T-03 selesai | [T-09](T-09_notebook-eda-dan-catatan-temuan.md) |

### FASE 3 — Pra-pemrosesan, fitur, dan pembagian data

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-10 | Fitur riwayat dan notebook pra-pemrosesan | Muhammad Al Fikri Akbar | T-09 selesai | [T-10](T-10_fitur-riwayat-dan-notebook-pra-pemrosesan.md) |
| T-11 | Split waktu dan pipeline anti-kebocoran | Muhammad Al Fikri Akbar | T-10 selesai | [T-11](T-11_split-waktu-dan-pipeline-anti-kebocoran.md) |

### FASE 4 — Modeling, tuning, dan evaluasi

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-12 | Latih tiga model dan validasi silang awal | Muhammad Al Fikri Akbar | T-11 selesai | [T-12](T-12_latih-tiga-model-dan-validasi-silang-awal.md) |
| T-13 | Tuning hiperparameter Decision Tree dan Logistic Regression | Muhammad Al Fikri Akbar | T-12 selesai | [T-13](T-13_tuning-hiperparameter-decision-tree-dan-logistic-regression.md) |
| T-14 | Evaluasi final pada data uji | Azizul Rizki Mahadi | T-13 selesai | [T-14](T-14_evaluasi-final-pada-data-uji.md) |

### FASE 5 — Analisis dan kesimpulan

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-15 | Feature importance, visualisasi pohon, dan aturan | Muhammad Al Fikri Akbar | T-14 selesai | [T-15](T-15_feature-importance-visualisasi-pohon-dan-aturan.md) |
| T-16 | Analisis kesalahan pada data uji | Azizul Rizki Mahadi | T-14 selesai | [T-16](T-16_analisis-kesalahan-pada-data-uji.md) |
| T-17 | Keterbatasan, kesimpulan, dan saran | Azizul Rizki Mahadi | T-14, T-15, T-16 selesai | [T-17](T-17_keterbatasan-kesimpulan-dan-saran.md) |

### FASE 6 — Nilai tambah (opsional)

Kerjakan hanya jika seluruh tahap wajib selesai atau berjalan paralel tanpa mengganggu.
Kalau waktu sempit, lewati dan catat di progress doc.

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-18 | Decision Tree dari nol (opsional) | Muhammad Al Fikri Akbar | T-12 selesai | [T-18](T-18_decision-tree-dari-nol-opsional.md) |
| T-19 | Simpan model dan demo Streamlit (opsional) | Muhammad Al Fikri Akbar | T-14 selesai | [T-19](T-19_simpan-model-dan-demo-streamlit-opsional.md) |

### FASE 7 — Laporan dan review

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-20 | Bab Pendahuluan laporan | Abdul Hafidz | T-05, T-08 selesai | [T-20](T-20_bab-pendahuluan-laporan.md) |
| T-21 | Bab Landasan Teori laporan | Muhammad Al Fikri Akbar | T-06, T-07 selesai | [T-21](T-21_bab-landasan-teori-laporan.md) |
| T-22 | Bab Deskripsi dan Eksplorasi Data | Azizul Rizki Mahadi | T-09 selesai | [T-22](T-22_bab-deskripsi-dan-eksplorasi-data.md) |
| T-23 | Bab Metodologi | Muhammad Al Fikri Akbar | T-11 selesai | [T-23](T-23_bab-metodologi.md) |
| T-24 | Bab Hasil, Pembahasan, Keterbatasan, dan Kesimpulan | Azizul Rizki Mahadi | T-14, T-15, T-16, T-17 selesai | [T-24](T-24_bab-hasil-pembahasan-keterbatasan-dan-kesimpulan.md) |
| T-25 | Daftar pustaka APA dan verifikasi referensi | Abdul Hafidz | T-20 sampai T-24 selesai | [T-25](T-25_daftar-pustaka-apa-dan-verifikasi-referensi.md) |
| T-26 | Integrasi laporan final dan PDF | Abdul Hafidz | T-20, T-21, T-22, T-23, T-24, T-25 selesai | [T-26](T-26_integrasi-laporan-final-dan-pdf.md) |
| T-27 | Review silang laporan | Abdul Hafidz | T-26 selesai | [T-27](T-27_review-silang-laporan.md) |
| T-28 | Review silang kode dan reproduksibilitas | Abdul Hafidz | T-19 (jika dikerjakan), T-14 selesai | [T-28](T-28_review-silang-kode-dan-reproduksibilitas.md) |

### FASE 8 — Presentasi dan pengumpulan

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-29 | Slide presentasi 10 menit | Azizul Rizki Mahadi | T-24, T-26 selesai | [T-29](T-29_slide-presentasi-10-menit.md) |
| T-30 | Latihan tanya jawab | Abdul Hafidz | T-29 selesai | [T-30](T-30_latihan-tanya-jawab.md) |
| T-31 | Paket ZIP final dan pengumpulan LMS | Abdul Hafidz | T-26, T-27, T-28, T-29, T-30 selesai; lembar AI & kontribusi ditandatangani | [T-31](T-31_paket-zip-final-dan-pengumpulan-lms.md) |

### Administratif

| ID | Ticket | Pemilik | Prasyarat | File |
|---|---|---|---|---|
| T-32 | Penyesuaian komposisi kelompok menjadi tiga orang | Abdul Hafidz | T-01 selesai | [T-32](T-32_penyesuaian-komposisi-kelompok.md) |
| T-33 | Revisi komposisi kelompok dan pemerataan porsi tugas | Abdul Hafidz | T-32 selesai | [T-33](T-33_revisi-komposisi-kelompok.md) |
