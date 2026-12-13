# Prediksi Peluang Pembalap Naik Podium Formula 1 dengan Decision Tree

Proyek PjBL Mata Kuliah Machine Learning.
Metode utama: **Decision Tree** (klasifikasi biner podium/bukan podium).
Baseline: **Logistic Regression** dan **Dummy classifier**.
Data: Formula 1 World Championship (1950–2020), era hybrid **2014–2020**.

| | |
|---|---|
| Kelas | Rombel A |
| Nomor kelompok | `[No]` |
| Ketua | Abdul Hafidz |
| Anggota | Muhammad Al Fikri Akbar, Azizul Rizki Mahadi, Farhan Dwi Saputra, Alfa Julyana |
| Dosen | Marisha Pertiwi, S.Tr.Kom., M.Kom. |

> Revisi roster 2026-12-13: Farhan Dwi Saputra dan Alfa Julyana dimasukkan kembali atas instruksi Farhan. Kelompok menjadi 5 orang; persetujuan ketua dan dosen masih harus dikonfirmasi. `[No]` kelompok diisi manusia.

## Baca dulu sebelum bekerja

1. [`AGENTS.md`](AGENTS.md) — aturan kerja wajib untuk semua AI agent.
2. [`tickets/README.md`](tickets/README.md) — indeks ticket berurutan; satu ticket = satu
   file di folder [`tickets/`](tickets/).
3. [`progress/agent_identity.md`](progress/agent_identity.md) — catat identitas sesi.
4. Tabel **Status progres** di bawah — cek prasyarat ticket.

Aturan inti: **satu ticket satu pemilik**. Agent hanya boleh mengerjakan ticket milik
orang yang diwakilinya. Dilarang `git push`; hanya `git add` + `git commit` dengan pesan
bahasa Indonesia.

## Ringkasan metode

| Aspek | Nilai |
|---|---|
| Target | `podium = 1` jika `positionOrder <= 3`, selain itu `0` |
| Fitur | `grid`, `driver_form`, `constructor_form`, `constructor`, `circuitId` |
| Split | Latih 2014–2018, uji 2019–2020 (berurutan waktu) |
| Validasi tuning | `TimeSeriesSplit(n_splits=4)` pada data latih |
| Metrik utama | ROC-AUC dan F1 kelas podium; dilengkapi precision, recall, confusion matrix, kurva PR |
| Seed | `random_state=42` |

## Struktur repositori

```
pjbl-ml-f1-podium/
├── AGENTS.md                  # aturan kerja AI agent
├── tickets/                   # satu file per ticket, urut T-00 .. T-31
│   ├── README.md              # indeks urutan + pemilik + prasyarat
│   └── T-XX_<slug>.md         # isi lengkap satu ticket
├── README.md                  # file ini + tabel progres
├── requirements.txt
├── data/
│   ├── README_data.md         # sumber, lisensi, tanggal akses, etika
│   ├── data_dictionary.md     # definisi fitur
│   └── raw/                   # CSV Kaggle (tidak di-commit)
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_preprocessing.ipynb
│   └── 03_modeling_evaluation.ipynb
├── src/
│   ├── features.py            # pembuatan fitur
│   ├── split.py               # split waktu + preprocessor
│   └── from_scratch_tree.py   # opsional
├── scripts/
│   ├── download_data.py       # unduh/cek dataset
│   └── cek_dataset.py         # hitung baris & fitur untuk formulir
├── models/                    # model .joblib (tidak di-commit)
├── app/                       # demo Streamlit (opsional)
├── reports/
│   ├── figures/               # grafik hasil
│   ├── tables/                # tabel hasil (CSV)
│   └── laporan/               # laporan final PDF
├── docs/
│   ├── sumber/                # PDF soal + DOCX modul
│   ├── proposal/              # draf proposal
│   ├── laporan/               # bab laporan
│   ├── review/                # hasil review silang
│   ├── bukti/                 # tangkapan layar pendaftaran/pengumpulan
│   ├── log_ai/                # log penggunaan AI per anggota
│   ├── lembar_ai.md
│   ├── lembar_kontribusi.md
│   ├── konsultasi.md
│   ├── referensi.md
│   ├── pendaftaran.md
│   └── angka_formulir.md
└── progress/                  # dokumentasi proses tiap ticket
```

## Hasil utama

Decision Tree final memakai criterion entropy, max_depth 5, dan min_samples_leaf 50.
Pada data uji 2019–2020: ROC-AUC **0,9287**, F1 **0,6516**, precision **0,5153**,
recall **0,8860**. Logistic Regression memperoleh ROC-AUC 0,9253 dan F1 0,6781,
sedangkan Dummy memperoleh ROC-AUC 0,5000 dan F1 0. Jadi Decision Tree unggul tipis
pada AUC, tetapi kalah F1 dari baseline linear.

## Cara menjalankan

Windows PowerShell, dari akar repositori:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts/download_data.py --check
python scripts/cek_dataset.py
python scripts/run_experiment.py
jupyter notebook
streamlit run app/app.py
```

Jalankan notebook berurutan: `01_eda.ipynb`, `02_preprocessing.ipynb`, lalu
`03_modeling_evaluation.ipynb`. Jika CSV belum ada, unduh snapshot Kaggle version 10
sesuai `data/README_data.md` ke `data/raw/`. Dataset bersih hasil penggabungan juga
tersedia di `data/dataset_bersih_2014_2020.csv`.

## Dataset

Nama: Formula 1 World Championship (1950–2020).
Sumber: Kaggle. Lisensi, tanggal akses, dan cara memperoleh: lihat
[`data/README_data.md`](data/README_data.md).

## Status progres

Legenda: `belum` · `dikerjakan` · `review` · `selesai` · `blocked`.
Satu baris hanya boleh diubah oleh pemilik ticket-nya.

| ID | Ticket | Pemilik | Status | Dokumen | Commit | Tanggal |
|---|---|---|---|---|---|---|
| T-00 | Starter proyek (prasyarat) | AI scaffolder | selesai | [doc](progress/T-00_starter.md) | `8ed874a` | 2026-12-02 |
| T-01 | Verifikasi repo & lingkungan | Abdul Hafidz | selesai | [doc](progress/T-01_verifikasi-lingkungan.md) | `a1de402` | 2026-12-02 |
| T-02 | Unduh dataset & sumber data | Azizul Rizki Mahadi | selesai | [doc](progress/T-02_dataset.md) | `90bc983` | 2026-12-02 |
| T-03 | Data dictionary & angka formulir | Azizul Rizki Mahadi | selesai | [doc](progress/T-03_data-dictionary.md) | `d412c6f` | 2026-12-02 |
| T-04 | Pendaftaran metode & dataset | Abdul Hafidz | selesai | [doc](progress/T-04_pendaftaran.md) | `c2096c4` | 2026-12-03 |
| T-05 | Rumusan masalah & metrik | Abdul Hafidz | review | [doc](progress/T-05_rumusan-masalah.md) | — | 2026-12-13 |
| T-06 | Teori Decision Tree | Farhan Dwi Saputra | review | [doc](progress/T-06_draf-teori-decision-tree.md) | — | 2026-12-13 |
| T-07 | Teori baseline & metrik | Alfa Julyana | review | [doc](progress/T-07_draf-teori-baseline-dan-metrik-evaluasi.md) | — | 2026-12-13 |
| T-08 | Rakit proposal & slide singkat | Abdul Hafidz | review | [doc](progress/T-08_rakit-proposal-3-5-halaman-dan-slide-singkat.md) | — | 2026-12-13 |
| T-09 | Notebook EDA & temuan | Azizul Rizki Mahadi | review | [doc](progress/T-09_notebook-eda-dan-catatan-temuan.md) | — | 2026-12-13 |
| T-10 | Fitur riwayat & pra-pemrosesan | Muhammad Al Fikri Akbar | review | [doc](progress/T-10_fitur-riwayat-dan-notebook-pra-pemrosesan.md) | — | 2026-12-13 |
| T-11 | Split waktu & pipeline | Muhammad Al Fikri Akbar | review | [doc](progress/T-11_split-waktu-dan-pipeline-anti-kebocoran.md) | — | 2026-12-13 |
| T-12 | Latih 3 model & CV awal | Muhammad Al Fikri Akbar | review | [doc](progress/T-12_latih-tiga-model-dan-validasi-silang-awal.md) | — | 2026-12-13 |
| T-13 | Tuning Decision Tree & LR | Muhammad Al Fikri Akbar | review | [doc](progress/T-13_tuning-hiperparameter-decision-tree-dan-logistic-regression.md) | — | 2026-12-13 |
| T-14 | Evaluasi final data uji | Azizul Rizki Mahadi | review | [doc](progress/T-14_evaluasi-final-pada-data-uji.md) | — | 2026-12-13 |
| T-15 | Feature importance & pohon | Farhan Dwi Saputra | review | [doc](progress/T-15_feature-importance-visualisasi-pohon-dan-aturan.md) | — | 2026-12-13 |
| T-16 | Analisis kesalahan | Alfa Julyana | review | [doc](progress/T-16_analisis-kesalahan-pada-data-uji.md) | — | 2026-12-13 |
| T-17 | Keterbatasan & kesimpulan | Alfa Julyana | review | [doc](progress/T-17_keterbatasan-kesimpulan-dan-saran.md) | — | 2026-12-13 |
| T-18 | Decision Tree dari nol (opsional) | Farhan Dwi Saputra | review | [doc](progress/T-18_decision-tree-dari-nol-opsional.md) | — | 2026-12-13 |
| T-19 | Model tersimpan & demo (opsional) | Muhammad Al Fikri Akbar | review | [doc](progress/T-19_simpan-model-dan-demo-streamlit-opsional.md) | — | 2026-12-13 |
| T-20 | Bab Pendahuluan | Abdul Hafidz | review | [doc](progress/T-20_bab-pendahuluan-laporan.md) | — | 2026-12-13 |
| T-21 | Bab Landasan Teori | Farhan Dwi Saputra | review | [doc](progress/T-21_bab-landasan-teori-laporan.md) | — | 2026-12-13 |
| T-22 | Bab Data & EDA | Azizul Rizki Mahadi | review | [doc](progress/T-22_bab-deskripsi-dan-eksplorasi-data.md) | — | 2026-12-13 |
| T-23 | Bab Metodologi | Muhammad Al Fikri Akbar | review | [doc](progress/T-23_bab-metodologi.md) | — | 2026-12-13 |
| T-24 | Bab Hasil & Pembahasan | Alfa Julyana | review | [doc](progress/T-24_bab-hasil-pembahasan-keterbatasan-dan-kesimpulan.md) | — | 2026-12-13 |
| T-25 | Pustaka APA & verifikasi | Abdul Hafidz | review | [doc](progress/T-25_daftar-pustaka-apa-dan-verifikasi-referensi.md) | — | 2026-12-13 |
| T-26 | Integrasi laporan & PDF | Abdul Hafidz | review | [doc](progress/T-26_integrasi-laporan-final-dan-pdf.md) | — | 2026-12-13 |
| T-27 | Review silang laporan | Farhan Dwi Saputra | review | [doc](progress/T-27_review-silang-laporan.md) | — | 2026-12-13 |
| T-28 | Review kode & reproduksibilitas | Azizul Rizki Mahadi | review | [doc](progress/T-28_review-silang-kode-dan-reproduksibilitas.md) | — | 2026-12-13 |
| T-29 | Slide presentasi 10 menit | Azizul Rizki Mahadi | review | [doc](progress/T-29_slide-presentasi-10-menit.md) | — | 2026-12-13 |
| T-30 | Latihan tanya jawab | Alfa Julyana | review | [doc](progress/T-30_latihan-tanya-jawab.md) | — | 2026-12-13 |
| T-31 | Paket ZIP & pengumpulan | Abdul Hafidz | review | [doc](progress/T-31_paket-zip-final-dan-pengumpulan-lms.md) | — | 2026-12-13 |
| T-32 | Penyesuaian komposisi kelompok | Abdul Hafidz | selesai | [doc](progress/T-32_penyesuaian-komposisi-kelompok.md) | `87d2a9e` | 2026-12-02 |
| T-33 | Revisi komposisi & pemerataan porsi | Abdul Hafidz | selesai | [doc](progress/T-33_revisi-komposisi-kelompok.md) | `9b081fe` | 2026-12-02 |

## Catatan

- Repositori tidak boleh privat saat penilaian, atau dosen diberi akses. Unggah ke GitHub
  dilakukan **oleh manusia**, bukan agent.
- Semua angka di laporan harus berasal dari eksperimen sendiri dan bisa dilacak ke
  `reports/tables/` atau `reports/figures/`.
- Penggunaan AI wajib dideklarasikan di `docs/lembar_ai.md` dan dicatat per sesi di
  `docs/log_ai/`.
