# Prediksi Peluang Pembalap Naik Podium Formula 1 dengan Decision Tree

Proyek PjBL Mata Kuliah Machine Learning.
Metode utama: **Decision Tree** (klasifikasi biner podium/bukan podium).
Baseline: **Logistic Regression** dan **Dummy classifier**.
Data: Formula 1 World Championship (1950–2020), era hybrid **2014–2020**.

| | |
|---|---|
| Kelas | `[Kelas]` |
| Nomor kelompok | `[No]` |
| Ketua | Abdul Hafidz |
| Anggota | Muhammad Al Fikri Akbar, Azizul Rizki Mahadi |
| Dosen | Marisha Pertiwi, S.Tr.Kom., M.Kom. |

> `[Kelas]`, `[No]`, dan NIM diisi oleh manusia. Agent dilarang mengarang identitas.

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

## Cara menjalankan

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 1. Unduh dataset ke data/raw/ (butuh Kaggle CLI) atau unduh manual dari Kaggle
python scripts/download_data.py
python scripts/download_data.py --check

# 2. Cek angka dataset
python scripts/cek_dataset.py

# 3. Jalankan notebook berurutan
jupyter notebook
#    notebooks/01_eda.ipynb
#    notebooks/02_preprocessing.ipynb
#    notebooks/03_modeling_evaluation.ipynb

# 4. Opsional: demo
streamlit run app/app.py
```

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
| T-05 | Rumusan masalah & metrik | Abdul Hafidz | review | [doc](progress/T-05_rumusan-masalah.md) | `c4a536a` | 2026-12-03 |
| T-06 | Teori Decision Tree | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-07 | Teori baseline & metrik | Azizul Rizki Mahadi | belum | — | — | — |
| T-08 | Rakit proposal & slide singkat | Abdul Hafidz | belum | — | — | — |
| T-09 | Notebook EDA & temuan | Azizul Rizki Mahadi | belum | — | — | — |
| T-10 | Fitur riwayat & pra-pemrosesan | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-11 | Split waktu & pipeline | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-12 | Latih 3 model & CV awal | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-13 | Tuning Decision Tree & LR | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-14 | Evaluasi final data uji | Azizul Rizki Mahadi | belum | — | — | — |
| T-15 | Feature importance & pohon | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-16 | Analisis kesalahan | Azizul Rizki Mahadi | belum | — | — | — |
| T-17 | Keterbatasan & kesimpulan | Azizul Rizki Mahadi | belum | — | — | — |
| T-18 | Decision Tree dari nol (opsional) | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-19 | Model tersimpan & demo (opsional) | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-20 | Bab Pendahuluan | Abdul Hafidz | belum | — | — | — |
| T-21 | Bab Landasan Teori | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-22 | Bab Data & EDA | Azizul Rizki Mahadi | belum | — | — | — |
| T-23 | Bab Metodologi | Muhammad Al Fikri Akbar | belum | — | — | — |
| T-24 | Bab Hasil & Pembahasan | Azizul Rizki Mahadi | belum | — | — | — |
| T-25 | Pustaka APA & verifikasi | Abdul Hafidz | belum | — | — | — |
| T-26 | Integrasi laporan & PDF | Abdul Hafidz | belum | — | — | — |
| T-27 | Review silang laporan | Abdul Hafidz | belum | — | — | — |
| T-28 | Review kode & reproduksibilitas | Abdul Hafidz | belum | — | — | — |
| T-29 | Slide presentasi 10 menit | Azizul Rizki Mahadi | belum | — | — | — |
| T-30 | Latihan tanya jawab | Abdul Hafidz | belum | — | — | — |
| T-31 | Paket ZIP & pengumpulan | Abdul Hafidz | belum | — | — | — |
| T-32 | Penyesuaian komposisi kelompok | Abdul Hafidz | selesai | [doc](progress/T-32_penyesuaian-komposisi-kelompok.md) | `87d2a9e` | 2026-12-02 |
| T-33 | Revisi komposisi & pemerataan porsi | Abdul Hafidz | selesai | [doc](progress/T-33_revisi-komposisi-kelompok.md) | `9b081fe` | 2026-12-02 |

## Catatan

- Repositori tidak boleh privat saat penilaian, atau dosen diberi akses. Unggah ke GitHub
  dilakukan **oleh manusia**, bukan agent.
- Semua angka di laporan harus berasal dari eksperimen sendiri dan bisa dilacak ke
  `reports/tables/` atau `reports/figures/`.
- Penggunaan AI wajib dideklarasikan di `docs/lembar_ai.md` dan dicatat per sesi di
  `docs/log_ai/`.
