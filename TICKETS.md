# TICKETS — Proyek PjBL ML: Prediksi Podium F1 dengan Decision Tree

Dokumen ini adalah daftar pekerjaan resmi. Aturannya ada di `AGENTS.md` dan wajib dibaca
lebih dulu.

## Cara memakai

1. Cari ticket berdasarkan ID. Baca **seluruh** isinya, termasuk prasyarat.
2. Cek kolom **Pemilik**. Kalau bukan orang yang kamu wakili, **jangan dikerjakan**
   (`AGENTS.md` Bagian 3).
3. Cek prasyarat di tabel progres `README.md`. Kalau belum `selesai`, ticket berstatus
   `blocked`.
4. Kerjakan hanya **Output** dan penuhi **Definition of Done**.
5. Setiap ticket selesai: tulis `progress/T-XX_<slug>.md`, update baris README, lalu commit
   bahasa Indonesia. Tanpa push.

Setiap ticket otomatis boleh mengubah: `progress/T-XX_<slug>.md`,
`docs/log_ai/<nama yang diwakili>.md` (append-only), dan **satu baris** ticket itu di
`README.md`. File lain hanya yang tercantum di ticket.

Status ticket **tidak** ditulis di file ini; status ada di `README.md`.

---

## Peta fase

| Fase | Ticket | Fokus | Pemilik utama |
|---|---|---|---|
| 0 | T-01 – T-04 | Repo, dataset, pendaftaran | Abdul, Azizul |
| 1 | T-05 – T-08 | Proposal & teori | Abdul, Farhan, Alfa |
| 2 | T-09 | EDA | Azizul |
| 3 | T-10 – T-11 | Pra-pemrosesan & split | Fikri |
| 4 | T-12 – T-14 | Modeling, tuning, evaluasi | Farhan, Alfa |
| 5 | T-15 – T-17 | Analisis & kesimpulan | Farhan, Alfa |
| 6 | T-18 – T-19 | Nilai tambah (opsional) | Farhan, Fikri |
| 7 | T-20 – T-28 | Laporan & review | semua |
| 8 | T-29 – T-31 | Presentasi & pengumpulan | Alfa, Abdul |

---

## FASE 0 — Persiapan

### T-00 — Starter proyek (prasyarat, bukan ticket tim)

| | |
|---|---|
| **Pemilik** | AI scaffolder (di luar tim) |
| **Status awal** | selesai |
| **Prasyarat** | — |

**Tujuan:** menyediakan struktur folder, aturan, ticket, dan template yang dipakai tim.

**Output:**
- `AGENTS.md`, `TICKETS.md`, `README.md`
- `docs/sumber/` berisi PDF soal dan DOCX modul
- `progress/T-00_starter.md`

**DoD:** struktur bisa dibuka, aturan terbaca, ticket lengkap. Dokumentasi: `progress/T-00_starter.md`.

---

### T-01 — Verifikasi repositori dan lingkungan kerja

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-00 selesai |
| **Estimasi** | 30–45 menit |

**Tujuan:** memastikan repo dan lingkungan Python jalan, dan semua anggota bisa membukanya.

**Langkah:**
1. Jalankan `python3 -m venv .venv`, aktifkan, lalu `pip install -r requirements.txt`.
2. Jalankan `jupyter --version` dan pastikan notebook bisa dibuka.
3. Cek `.gitignore` sudah menutup `.venv/`, `data/raw/*.csv`, model biner, dan kredensial.
4. Bagikan folder repo ke 4 anggota lain (lewat media yang disepakati; **jangan push**).
5. Catat hasil verifikasi dan tanggal di `docs/konsultasi.md` baris pertama (status awal).
6. Setelah paket terpasang, jalankan `pip freeze > requirements.txt` agar versi terkunci.

**Output:**
- `requirements.txt` berisi versi nyata hasil freeze.
- `docs/konsultasi.md` terisi satu baris verifikasi.
- `progress/T-01_verifikasi-lingkungan.md`.

**DoD:**
- [ ] `python -c "import pandas, sklearn, matplotlib, seaborn"` tidak error.
- [ ] `jupyter --version` menghasilkan output yang disalin ke progress doc.
- [ ] Semua anggota tercatat sudah menerima repo.
- [ ] Tidak ada file rahasia yang ikut ter-commit.

**File yang boleh diubah:** `requirements.txt`, `docs/konsultasi.md` (append), `.gitignore`.

---

### T-02 — Unduh dataset dan tulis sumber data

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-01 selesai |
| **Estimasi** | 45–60 menit |

**Tujuan:** menyediakan data mentah yang sah dan terdokumentasi.

**Langkah:**
1. Unduh dataset "Formula 1 World Championship (1950–2020)" dari Kaggle. Bisa lewat
   `python scripts/download_data.py` (butuh Kaggle CLI) atau unduh manual lalu ekstrak.
2. Pastikan ada 6 CSV di `data/raw/`: `results.csv`, `races.csv`, `constructors.csv`,
   `circuits.csv`, `drivers.csv`, `qualifying.csv`.
3. Jalankan pemeriksaan: `python scripts/download_data.py --check`.
4. Isi `data/README_data.md`: nama dataset, tautan, lisensi (baca halaman Kaggle), tanggal
   akses, sumber asli (Ergast), cara memperoleh, dan catatan etika/UU PDP.

**Output:**
- `data/raw/*.csv` (tidak di-commit).
- `data/README_data.md` terisi lengkap.
- `progress/T-02_dataset.md`.

**DoD:**
- [ ] Enam CSV ada dan terbaca `pandas.read_csv(..., na_values=["\\N"])`.
- [ ] Lisensi dan tanggal akses tertulis, bukan dikira-kira.
- [ ] Catatan etika: data publik, tidak memakai atribut pribadi sebagai fitur.
- [ ] `python scripts/download_data.py --check` lulus (output disalin).

**File yang boleh diubah:** `data/README_data.md`, `data/raw/` (lokal), `scripts/download_data.py`.

---

### T-03 — Data dictionary dan angka untuk formulir pendaftaran

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-02 selesai |
| **Estimasi** | 45 menit |

**Tujuan:** menyediakan definisi fitur dan angka nyata (baris, fitur, proporsi target)
untuk formulir pendaftaran. Dilarang mengarang angka.

**Langkah:**
1. Jalankan `python scripts/cek_dataset.py` dan salin seluruh output.
2. Catat jumlah baris setelah merge + filter 2014–2020, jumlah fitur input (5), dan
   proporsi kelas `podium`.
3. Lengkapi `data/data_dictionary.md` untuk: `grid`, `driver_form`, `constructor_form`,
   `constructor`, `circuitId`, `podium` (tipe, deskripsi, asal, aturan).
4. Tulis ringkasan angka ke `docs/angka_formulir.md` beserta perintah yang dipakai.

**Output:**
- `data/data_dictionary.md` lengkap.
- `docs/angka_formulir.md` berisi output nyata + perintah.
- `progress/T-03_data-dictionary.md`.

**DoD:**
- [ ] Angka di `docs/angka_formulir.md` sama persis dengan output perintah.
- [ ] Baris ≥ 500 dan fitur ≥ 5 (syarat soal) ditunjukkan dengan angka.
- [ ] Setiap fitur punya deskripsi dan asal tabel.
- [ ] Tidak ada fitur terlarang (lihat `AGENTS.md` Bagian 9) yang masuk daftar.

**File yang boleh diubah:** `data/data_dictionary.md`, `docs/angka_formulir.md`, `scripts/cek_dataset.py`.

---

### T-04 — Pendaftaran metode dan dataset

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-03 selesai |
| **Estimasi** | 30 menit |

**Tujuan:** mengunci metode, dataset, dan topik di kelas sesuai aturan dosen.

**Langkah:**
1. Isi `docs/pendaftaran.md` mengikuti Lampiran A (identitas, metode, baseline, jenis tugas,
   judul, dataset, jumlah baris/fitur, target, alasan 3–5 kalimat, waktu kirim).
2. Kirim Google Form dan unggah ke Google Classroom sesuai tenggat.
3. Simpan bukti: `docs/bukti/pendaftaran_YYYYMMDD.png` (tangkapan formulir terkirim).
4. Catat status alokasi metode (diterima/ditolak) di `docs/pendaftaran.md`.
5. Kalau metode/dataset sudah diambil kelompok lain, **berhenti dan tanya ketua/dosen**;
   jangan mengganti sendiri.

**Output:**
- `docs/pendaftaran.md` terisi + status alokasi.
- `docs/bukti/pendaftaran_YYYYMMDD.png`.
- `progress/T-04_pendaftaran.md`.

**DoD:**
- [ ] Angka baris/fitur sama dengan `docs/angka_formulir.md`.
- [ ] Ada bukti waktu pengiriman.
- [ ] Alasan pemilihan metode 3–5 kalimat, bukan salinan modul.
- [ ] Status alokasi jelas (menunggu/diterima).

**File yang boleh diubah:** `docs/pendaftaran.md`, `docs/bukti/`.

---

## FASE 1 — Proposal dan landasan teori

### T-05 — Perumusan masalah, tujuan, dan metrik keberhasilan

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-04 selesai |
| **Estimasi** | 60 menit |

**Tujuan:** menetapkan masalah dan ukuran keberhasilan **sebelum** melihat hasil model.

**Langkah:**
1. Tulis `docs/proposal/01_masalah.md` berisi: latar belakang, rumusan masalah, siapa yang
   membutuhkan, tujuan (4 poin), metrik keberhasilan, non-goals, dan ruang lingkup.
2. Metrik wajib: ROC-AUC dan F1 kelas podium lebih baik dari Dummy dan sebanding/lebih baik
   dari Logistic Regression, tanpa kebocoran, reproducible.
3. Tulis batasan: era 2014–2020, data uji 2019–2020, fitur yang tersedia sebelum balapan.

**Output:**
- `docs/proposal/01_masalah.md`.
- `progress/T-05_rumusan-masalah.md`.

**DoD:**
- [ ] Metrik ditetapkan sebelum eksperimen dan tidak diubah setelah melihat hasil.
- [ ] Ada kalimat eksplisit "yang tidak termasuk ruang lingkup".
- [ ] Rumusan masalah bisa dijawab dengan angka (bukan pertanyaan filosofis).

**File yang boleh diubah:** `docs/proposal/01_masalah.md`.

---

### T-06 — Draf teori Decision Tree

| | |
|---|---|
| **Pemilik** | Farhan Dwi Saputra |
| **Prasyarat** | T-04 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menjelaskan Decision Tree dengan bahasa sendiri, cukup untuk menjawab tanya jawab.

**Langkah:**
1. Tulis `docs/proposal/02_teori_decision_tree.md`: cara kerja, analogi 20 pertanyaan,
   Gini, entropy, information gain, pemilihan split, kriteria berhenti, hiperparameter
   (`max_depth`, `min_samples_leaf`, `criterion`, `ccp_alpha`, `class_weight`).
2. Jelaskan asumsi, kelebihan, keterbatasan (overfitting, tidak stabil, batas tegak lurus,
   bias fitur banyak nilai).
3. Tambahkan 2 referensi terverifikasi ke `docs/referensi.md` (buku CART / ESL / dokumentasi
   scikit-learn). Buka sumbernya; jangan mengarang detail bibliografi.

**Output:**
- `docs/proposal/02_teori_decision_tree.md`.
- `docs/referensi.md` bertambah 2 baris terverifikasi.
- `progress/T-06_teori-decision-tree.md`.

**DoD:**
- [ ] Rumus Gini dan entropy benar dan dijelaskan artinya.
- [ ] Ditulis dengan kalimat sendiri; tidak ada paragraf salin-tempel.
- [ ] Setiap hiperparameter dijelaskan efeknya.
- [ ] Dua referensi sudah dibuka dan dicatat tanggal aksesnya.

**File yang boleh diubah:** `docs/proposal/02_teori_decision_tree.md`, `docs/referensi.md` (append).

---

### T-07 — Draf teori baseline dan metrik evaluasi

| | |
|---|---|
| **Pemilik** | Alfa Julyana |
| **Prasyarat** | T-04 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menjelaskan Logistic Regression, Dummy, dan metrik evaluasi dengan benar.

**Langkah:**
1. Tulis `docs/proposal/03_teori_baseline_metrik.md`: Logistic Regression (sigmoid, log-odds,
   kebutuhan scaling, koefisien), Dummy (batas bawah), dan alasan memakai baseline.
2. Jelaskan metrik: accuracy, precision, recall, F1, ROC-AUC, kurva PR, confusion matrix,
   dan mengapa akurasi menyesatkan pada kelas tidak seimbang.
3. Jelaskan hubungan ambang 0,5 dengan precision/recall.
4. Tambahkan 2 referensi terverifikasi ke `docs/referensi.md`.

**Output:**
- `docs/proposal/03_teori_baseline_metrik.md`.
- `docs/referensi.md` bertambah 2 baris.
- `progress/T-07_teori-baseline-metrik.md`.

**DoD:**
- [ ] Definisi tiap metrik benar dan diberi contoh interpretasi podium.
- [ ] Dijelaskan kapan precision lebih penting daripada recall (dan sebaliknya).
- [ ] Ditulis dengan bahasa sendiri.
- [ ] Referensi sudah dibuka dan dicatat.

**File yang boleh diubah:** `docs/proposal/03_teori_baseline_metrik.md`, `docs/referensi.md` (append).

---

### T-08 — Rakit proposal 3–5 halaman dan slide singkat

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-05, T-06, T-07 selesai |
| **Estimasi** | 120 menit |

**Tujuan:** menghasilkan luaran Tahap 1: proposal 3–5 halaman + presentasi singkat.

**Langkah:**
1. Gabungkan `01_masalah.md`, `02_teori_decision_tree.md`, `03_teori_baseline_metrik.md`
   menjadi `docs/proposal/proposal.md` dengan urutan sistematika Bab 4.3 modul.
2. Tambahkan bagian dataset (ringkas dari `data/README_data.md`), rencana metodologi,
   jadwal, pembagian tugas, dan daftar pustaka (hanya dari `docs/referensi.md`).
3. Ekspor ke PDF: `reports/proposal/proposal_kelompok[No].pdf`. Hitung halaman; harus 3–5.
4. Buat 3–5 slide: `reports/slides/proposal_singkat.pdf` (atau `.pptx` + PDF).
5. Minta minimal 2 anggota membaca ulang; catat nama pemeriksa di progress doc.

**Output:**
- `docs/proposal/proposal.md`, `reports/proposal/proposal_kelompok[No].pdf`.
- `reports/slides/proposal_singkat.pdf`.
- `progress/T-08_proposal.md`.

**DoD:**
- [ ] PDF 3–5 halaman, terbuka normal.
- [ ] Semua angka berasal dari `docs/angka_formulir.md` / output nyata.
- [ ] Daftar pustaka hanya berisi referensi yang sudah diverifikasi.
- [ ] Slide menjawab: masalah, data, metode, metrik, rencana.

**File yang boleh diubah:** `docs/proposal/`, `reports/proposal/`, `reports/slides/proposal_singkat.*`.

---

## FASE 2 — Eksplorasi data

### T-09 — Notebook EDA dan catatan temuan

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-02, T-03 selesai |
| **Estimasi** | 3–4 jam |

**Tujuan:** memahami data dan menghasilkan temuan yang memengaruhi pra-pemrosesan.

**Langkah:**
1. Buat `notebooks/01_eda.ipynb` dengan urutan: muat data → ukuran/tipe → statistik
   deskriptif → data hilang → distribusi target → podium per `grid` → podium per tim →
   podium per tahun → korelasi numerik → pencilan.
2. Setiap grafik disimpan ke `reports/figures/eda_XX_<nama>.png` dengan judul dan label sumbu.
3. Tulis interpretasi 2–3 kalimat per grafik: apa yang terlihat, kenapa mungkin, dampaknya
   ke pemodelan. Jangan mengarang angka.
4. Tulis `docs/eda_temuan.md`: temuan utama + keputusan pra-pemrosesan yang disarankan
   (misalnya penanganan `grid=0`, imputasi form, class imbalance).

**Output:**
- `notebooks/01_eda.ipynb` (Run All bersih).
- `reports/figures/eda_*.png`.
- `docs/eda_temuan.md`.
- `progress/T-09_eda.md`.

**DoD:**
- [ ] Notebook berjalan dari awal sampai akhir tanpa error.
- [ ] Semua 10 analisis di Bab 6.1 modul tercakup.
- [ ] Setiap grafik punya interpretasi tertulis.
- [ ] Data hilang, pencilan, dan ketidakseimbangan kelas dibahas.
- [ ] Angka di `docs/eda_temuan.md` ada di output notebook.

**File yang boleh diubah:** `notebooks/01_eda.ipynb`, `reports/figures/eda_*`, `docs/eda_temuan.md`.

---

## FASE 3 — Pra-pemrosesan, fitur, dan pembagian data

### T-10 — Fitur riwayat dan notebook pra-pemrosesan

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-09 selesai |
| **Estimasi** | 4–5 jam |

**Tujuan:** membangun tabel model dan fitur tanpa kebocoran data.

**Langkah:**
1. Buat `src/features.py` dengan fungsi: `load_raw()`, `build_base_table()`,
   `add_form_features()`, `filter_era()`, `build_dataset()`.
2. Ikuti urutan Bab 7.3 modul: hitung riwayat dari data penuh terurut waktu **sebelum**
   filter 2014–2020; `grid=0 → 21`; `driver_form` dengan `shift(1).rolling(5, min_periods=1)`;
   `constructor_form` diagregasi per `(constructorId, raceId)` dulu, baru rolling.
3. Buat `notebooks/02_preprocessing.ipynb` yang memanggil fungsi tersebut, menampilkan
   `df.shape`, proporsi target, dan tabel keputusan.
4. Tulis `docs/keputusan_preprocessing.md` (masalah → keputusan → alasan) untuk minimal 8
   keputusan di Bab 7.1.
5. Update `data/data_dictionary.md` bila ada detail baru.
6. Tambahkan self-check di `if __name__ == "__main__":`: cetak shape, jumlah nilai kosong,
   dan assert tidak ada kolom terlarang.

**Output:**
- `src/features.py`.
- `notebooks/02_preprocessing.ipynb` (bagian fitur).
- `docs/keputusan_preprocessing.md`.
- `progress/T-10_fitur-preprocessing.md`.

**DoD:**
- [ ] `python src/features.py` selesai tanpa error dan mencetak shape.
- [ ] Assert kolom terlarang lulus (`position`, `positionOrder`, `points`, dll. tidak masuk fitur).
- [ ] `constructor_form` tidak melihat hasil rekan setim di balapan yang sama.
- [ ] Data tetap terurut `year, round` setelah merge.
- [ ] Setiap keputusan punya alasan, bukan "karena modul".

**File yang boleh diubah:** `src/features.py`, `notebooks/02_preprocessing.ipynb`,
`docs/keputusan_preprocessing.md`, `data/data_dictionary.md`.

---

### T-11 — Split waktu dan pipeline anti-kebocoran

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

---

## FASE 4 — Modeling, tuning, dan evaluasi

### T-12 — Latih tiga model dan validasi silang awal

| | |
|---|---|
| **Pemilik** | Farhan Dwi Saputra |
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

---

### T-13 — Tuning hiperparameter Decision Tree dan Logistic Regression

| | |
|---|---|
| **Pemilik** | Farhan Dwi Saputra |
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

---

### T-14 — Evaluasi final pada data uji

| | |
|---|---|
| **Pemilik** | Alfa Julyana |
| **Prasyarat** | T-13 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** mengevaluasi tiga model final satu kali pada data uji dan menyimpan bukti.

**Langkah:**
1. Muat estimator terbaik dari T-13. Jalankan prediksi dan probabilitas pada `X_test`
   **satu kali**.
2. Hitung accuracy, precision, recall, F1, ROC-AUC untuk Dummy, LR tuned, DT tuned.
   Simpan `reports/tables/hasil_uji.csv`.
3. Simpan grafik: confusion matrix, kurva ROC, kurva PR untuk DT tuned ke
   `reports/figures/eval_*.png`.
4. Hitung AUC latih vs uji dan tulis selisihnya.
5. Tulis `docs/evaluasi.md`: tabel metrik, interpretasi tiap metrik dengan analogi podium,
   perbandingan model, kompromi ambang 0,5, dan peringatan overfitting/kebocoran.

**Output:**
- `reports/tables/hasil_uji.csv`.
- `reports/figures/eval_confusion.png`, `eval_roc.png`, `eval_pr.png`.
- `docs/evaluasi.md`.
- `progress/T-14_evaluasi.md`.

**DoD:**
- [ ] Data uji dipakai setelah semua keputusan model dikunci; hal ini ditulis.
- [ ] Tabel metrik tiga model lengkap.
- [ ] Angka di dokumen sama persis dengan CSV.
- [ ] AUC latih vs uji dibahas, bukan hanya ditampilkan.
- [ ] Tidak ada klaim "model bagus" tanpa membandingkan baseline.

**File yang boleh diubah:** `notebooks/03_modeling_evaluation.ipynb`,
`reports/tables/hasil_uji.csv`, `reports/figures/eval_*`, `docs/evaluasi.md`.

---

## FASE 5 — Analisis dan kesimpulan

### T-15 — Feature importance, visualisasi pohon, dan aturan

| | |
|---|---|
| **Pemilik** | Farhan Dwi Saputra |
| **Prasyarat** | T-14 selesai |
| **Estimasi** | 2 jam |

**Tujuan:** menjelaskan mengapa model memprediksi demikian, dalam bahasa manusia.

**Langkah:**
1. Ambil 15 fitur terpenting dari DT tuned; simpan grafik
   `reports/figures/feature_importance.png` dan tabel `reports/tables/feature_importance.csv`.
2. Visualisasikan pohon `max_depth=3` ke `reports/figures/tree_depth3.png`; simpan aturan
   teks ke `reports/tables/tree_rules.txt`.
3. Terjemahkan 2–3 jalur pohon menjadi kalimat biasa (contoh pola di Bab 12.2).
4. Tulis `docs/analisis_fitur.md`: interpretasi importance, aturan, dan pengingat bahwa
   importance bukan sebab-akibat.

**Output:**
- `reports/figures/feature_importance.png`, `reports/figures/tree_depth3.png`.
- `reports/tables/feature_importance.csv`, `reports/tables/tree_rules.txt`.
- `docs/analisis_fitur.md`.
- `progress/T-15_analisis-fitur.md`.

**DoD:**
- [ ] Importance berasal dari model tuned, bukan model default.
- [ ] Aturan pohon yang ditulis cocok dengan `tree_rules.txt`.
- [ ] Ada kalimat eksplisit "bukan hubungan sebab-akibat".
- [ ] Grafik terbaca (label, judul, ukuran).

**File yang boleh diubah:** `reports/figures/feature_importance.png`,
`reports/figures/tree_depth3.png`, `reports/tables/feature_importance.csv`,
`reports/tables/tree_rules.txt`, `docs/analisis_fitur.md`.

---

### T-16 — Analisis kesalahan pada data uji

| | |
|---|---|
| **Pemilik** | Alfa Julyana |
| **Prasyarat** | T-14 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** menemukan pola kesalahan, bukan sekadar menghitung jumlah.

**Langkah:**
1. Pisahkan false negative (podium terlewat) dan false positive (bukan podium ditebak podium).
2. Simpan `reports/tables/error_fn.csv` dan `reports/tables/error_fp.csv` (kolom penting:
   tahun, round, constructor, grid, probabilitas, target, prediksi).
3. Analisis distribusi: per tim, per rentang `grid`, per sirkuit, per tahun.
4. Tulis `docs/analisis_kesalahan.md`: jumlah FN/FP, pola yang ditemukan, dan penyebab
   yang masuk akal (insiden, safety car, strategi, hujan — fitur yang tidak tersedia).
5. Jangan mengubah model setelah melihat kesalahan; kalau ingin mengubah, ajukan dulu ke ketua.

**Output:**
- `reports/tables/error_fn.csv`, `reports/tables/error_fp.csv`.
- `docs/analisis_kesalahan.md`.
- `progress/T-16_analisis-kesalahan.md`.

**DoD:**
- [ ] FN dan FP dihitung dari data uji, bukan data latih.
- [ ] Ada minimal 3 pola kesalahan dengan angka pendukung.
- [ ] Dijelaskan keterbatasan fitur yang menyebabkan pola tersebut.
- [ ] Tidak ada pemilihan ulang model berdasarkan temuan ini.

**File yang boleh diubah:** `reports/tables/error_*.csv`, `docs/analisis_kesalahan.md`.

---

### T-17 — Keterbatasan, kesimpulan, dan saran

| | |
|---|---|
| **Pemilik** | Alfa Julyana |
| **Prasyarat** | T-14, T-15, T-16 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menjawab tujuan awal dengan angka sendiri dan menulis keterbatasan secara jujur.

**Langkah:**
1. Tulis `docs/kesimpulan.md`: jawaban untuk setiap tujuan di T-05, masing-masing dengan
   angka dari `hasil_uji.csv` / tabel lain.
2. Tulis minimal 6 keterbatasan dari Bab 12.4 modul, disesuaikan dengan hasil nyata.
3. Tulis saran pengembangan yang realistis (fitur kualifikasi, cuaca, Random Forest/GB,
   lebih banyak musim).
4. Jangan menyimpulkan lebih kuat daripada bukti (misalnya "model dapat dipakai produksi"
   tanpa dasar).

**Output:**
- `docs/kesimpulan.md`.
- `progress/T-17_kesimpulan.md`.

**DoD:**
- [ ] Setiap tujuan T-05 dijawab eksplisit.
- [ ] Setiap angka bisa dilacak ke file di `reports/`.
- [ ] Keterbatasan spesifik untuk proyek ini, bukan daftar umum.
- [ ] Tidak ada klaim yang tidak didukung hasil.

**File yang boleh diubah:** `docs/kesimpulan.md`.

---

## FASE 6 — Nilai tambah (opsional)

Kerjakan hanya jika seluruh tahap wajib selesai atau berjalan paralel tanpa mengganggu.
Kalau waktu sempit, lewati dan catat di progress doc.

### T-18 — Decision Tree dari nol (opsional)

| | |
|---|---|
| **Pemilik** | Farhan Dwi Saputra |
| **Prasyarat** | T-12 selesai |
| **Estimasi** | 3–4 jam |

**Tujuan:** nilai tambah implementasi inti algoritma dari nol sebagai pembanding.

**Langkah:**
1. Buat `src/from_scratch_tree.py`: `gini`, `best_split`, `build`, `predict_one` tanpa
   memakai `DecisionTreeClassifier`.
2. Bandingkan AUC dari nol vs scikit-learn pada fitur numerik yang sama
   (`grid`, `driver_form`, `constructor_form`), `max_depth=3`, `min_samples_leaf=10`.
3. Simpan hasil ke `reports/tables/from_scratch_vs_sklearn.csv`.
4. Tulis `docs/from_scratch.md`: cara kerja, perbedaan hasil, dan penyebabnya (penanganan
   ambang/seri).

**Output:**
- `src/from_scratch_tree.py` (bisa dijalankan: `python src/from_scratch_tree.py`).
- `reports/tables/from_scratch_vs_sklearn.csv`.
- `docs/from_scratch.md`.
- `progress/T-18_decision-tree-dari-nol.md`.

**DoD:**
- [ ] Skrip berjalan tanpa error dan mencetak dua AUC.
- [ ] Implementasi tidak memanggil model pohon scikit-learn.
- [ ] Selisih hasil dijelaskan, tidak disembunyikan.
- [ ] Ada self-check `gini([0, 0]) == 0` dan `gini([0, 1]) == 0.5`.

**File yang boleh diubah:** `src/from_scratch_tree.py`,
`reports/tables/from_scratch_vs_sklearn.csv`, `docs/from_scratch.md`.

---

### T-19 — Simpan model dan demo Streamlit (opsional)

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

---

## FASE 7 — Laporan dan review

### T-20 — Bab Pendahuluan laporan

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-05, T-08 selesai |
| **Estimasi** | 60 menit |

**Tujuan:** menulis bab 1 laporan (identitas, latar belakang, masalah, tujuan, metrik).

**Langkah:**
1. Buat `docs/laporan/01_pendahuluan.md`: halaman judul/identitas (nama, NIM, kelas,
   kelompok — isi `[NIM]`/`[Kelas]` dari data manusia, jangan dikarang), latar belakang,
   rumusan masalah, tujuan, metrik, ruang lingkup.
2. Gunakan isi T-05 yang sudah disetujui; perbaiki bahasa, jangan ubah substansi.
3. Tambahkan nomor tabel/gambar bila ada.

**Output:** `docs/laporan/01_pendahuluan.md`, `progress/T-20_bab-pendahuluan.md`.

**DoD:**
- [ ] Identitas lengkap (placeholder hanya jika data belum diberikan manusia).
- [ ] Rumusan masalah dan metrik konsisten dengan T-05.
- [ ] Tidak ada klaim hasil di bab pendahuluan.

**File yang boleh diubah:** `docs/laporan/01_pendahuluan.md`.

---

### T-21 — Bab Landasan Teori laporan

| | |
|---|---|
| **Pemilik** | Farhan Dwi Saputra |
| **Prasyarat** | T-06, T-07 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menggabungkan teori Decision Tree dan baseline menjadi satu bab yang runtut.

**Langkah:**
1. Buat `docs/laporan/02_teori.md` dari T-06 dan T-07.
2. Seragamkan notasi, hindari pengulangan, pertahankan makna tulisan penulis asli.
3. Pastikan tercakup: cara kerja, rumus inti, asumsi, hiperparameter, kelebihan,
   keterbatasan, dan teori baseline + metrik.
4. Jangan menambah referensi baru tanpa mencatatnya di `docs/referensi.md`.

**Output:** `docs/laporan/02_teori.md`, `progress/T-21_bab-teori.md`.

**DoD:**
- [ ] Tidak ada paragraf salin-tempel.
- [ ] Rumus konsisten dan benar.
- [ ] Mencakup Decision Tree dan baseline.
- [ ] Panjang wajar untuk laporan 12–20 halaman (sekitar 2–3 halaman).

**File yang boleh diubah:** `docs/laporan/02_teori.md`, `docs/referensi.md` (append).

---

### T-22 — Bab Deskripsi dan Eksplorasi Data

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-09 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menulis bab data: sumber, lisensi, data dictionary, EDA, dan interpretasi.

**Langkah:**
1. Buat `docs/laporan/03_data_eda.md`: sumber & lisensi & tanggal akses, ukuran data,
   data dictionary (tabel), temuan EDA, grafik bernomor, interpretasi.
2. Rujuk setiap gambar di teks ("lihat Gambar 3").
3. Tulis paragraf etika data (UU PDP, tidak memakai atribut pribadi sebagai fitur).

**Output:** `docs/laporan/03_data_eda.md`, `progress/T-22_bab-data-eda.md`.

**DoD:**
- [ ] Semua gambar dari `reports/figures/eda_*` dan diberi nomor.
- [ ] Interpretasi menyebut angka nyata.
- [ ] Data dictionary cocok dengan `data/data_dictionary.md`.
- [ ] Paragraf etika ada.

**File yang boleh diubah:** `docs/laporan/03_data_eda.md`.

---

### T-23 — Bab Metodologi

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-11 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menulis metodologi yang bisa direproduksi orang lain.

**Langkah:**
1. Buat `docs/laporan/04_metodologi.md`: pra-pemrosesan + alasan, fitur, split waktu,
   pipeline anti-leakage, tiga model, ruang tuning, metrik, dan `random_state`.
2. Sebut nama file/fungsi nyata (`src/features.py`, `src/split.py`) agar bisa dilacak.
3. Tambahkan tabel keputusan pra-pemrosesan ringkas.

**Output:** `docs/laporan/04_metodologi.md`, `progress/T-23_bab-metodologi.md`.

**DoD:**
- [ ] Langkah bisa diikuti dari nol tanpa menebak.
- [ ] Penjelasan anti-leakage eksplisit.
- [ ] Nama file/fungsi cocok dengan kode.
- [ ] Tidak ada hasil evaluasi di bab ini (hasil ada di T-24).

**File yang boleh diubah:** `docs/laporan/04_metodologi.md`.

---

### T-24 — Bab Hasil, Pembahasan, Keterbatasan, dan Kesimpulan

| | |
|---|---|
| **Pemilik** | Alfa Julyana |
| **Prasyarat** | T-14, T-15, T-16, T-17 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** menyatukan seluruh hasil menjadi bab hasil dan pembahasan.

**Langkah:**
1. Buat `docs/laporan/05_hasil_pembahasan.md`: tabel metrik tiga model, confusion matrix,
   ROC/PR, feature importance, pohon, analisis kesalahan, keterbatasan, kesimpulan, saran.
2. Setiap tabel/gambar diberi nomor, judul, dan dibahas minimal satu paragraf.
3. Bandingkan dengan baseline secara eksplisit dan jujur.
4. Jawab tujuan di T-05 satu per satu.

**Output:** `docs/laporan/05_hasil_pembahasan.md`, `progress/T-24_bab-hasil.md`.

**DoD:**
- [ ] Semua angka berasal dari `reports/tables/` dan `reports/figures/`.
- [ ] Tabel dan gambar bernomor serta dirujuk di teks.
- [ ] Perbandingan dengan Dummy dan LR jelas.
- [ ] Kesimpulan tidak melebihi bukti.

**File yang boleh diubah:** `docs/laporan/05_hasil_pembahasan.md`.

---

### T-25 — Daftar pustaka APA dan verifikasi referensi

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-20 sampai T-24 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** memastikan semua sitasi nyata, lengkap, dan format APA.

**Langkah:**
1. Kumpulkan semua referensi dari `docs/referensi.md`; buka satu per satu (DOI/URL/buku).
2. Tulis `docs/laporan/06_pustaka.md` dalam format APA, urut alfabetis.
3. Hapus referensi yang tidak bisa diverifikasi; catat penghapusan di progress doc.
4. Pastikan setiap klaim di laporan yang butuh sitasi punya rujukan.

**Output:** `docs/laporan/06_pustaka.md`, `docs/referensi.md` (status terverifikasi),
`progress/T-25_pustaka.md`.

**DoD:**
- [ ] Minimal 8 referensi kredibel (CART, ESL, scikit-learn, Kaggle, dokumentasi).
- [ ] Semua sudah dibuka/dicek; tidak ada referensi fiktif.
- [ ] Format APA konsisten.
- [ ] Tidak ada referensi yang tidak dikutip di teks.

**File yang boleh diubah:** `docs/laporan/06_pustaka.md`, `docs/referensi.md`.

---

### T-26 — Integrasi laporan final dan PDF

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-20, T-21, T-22, T-23, T-24, T-25 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** menghasilkan laporan final 12–20 halaman sesuai sistematika soal.

**Langkah:**
1. Buat `docs/laporan/00_cover.md` dan `docs/laporan/07_lampiran.md` (pernyataan AI,
   lembar kontribusi, potongan kode penting).
2. Gabungkan seluruh bab menjadi `reports/laporan/laporan_final.md`; beri nomor halaman,
   daftar isi, nomor tabel/gambar.
3. Ekspor ke PDF `reports/laporan/PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.pdf`
   memakai alat yang tersedia (LibreOffice/pandoc). Kalau tidak ada, hasilkan `.md` final
   dan **tanya ketua** untuk ekspor manual.
4. Hitung halaman isi (tanpa lampiran) dan catat; target 12–20.

**Output:**
- `reports/laporan/laporan_final.md`.
- `reports/laporan/PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.pdf`.
- `progress/T-26_laporan-final.md`.

**DoD:**
- [ ] PDF terbuka dan halaman isi 12–20.
- [ ] Sistematika sesuai Bab 14.1 modul.
- [ ] Semua tabel/gambar bernomor dan dirujuk.
- [ ] Identitas kelompok lengkap.
- [ ] Tidak ada placeholder `[NIM]` yang tertinggal (atau dicatat alasannya).

**File yang boleh diubah:** `docs/laporan/00_cover.md`, `docs/laporan/07_lampiran.md`,
`reports/laporan/`.

---

### T-27 — Review silang laporan

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-26 selesai |
| **Estimasi** | 2 jam |

**Tujuan:** menemukan kesalahan laporan sebelum dikumpulkan. Reviewer **tidak mengedit**
laporan; hanya menulis temuan.

**Langkah:**
1. Periksa: angka vs CSV, konsistensi istilah, kebocoran data, klaim berlebihan, sitasi,
   format APA, nomor tabel/gambar, halaman, placeholder, tata bahasa.
2. Tulis `docs/review/laporan_review.md` dengan tabel: lokasi (bab/halaman), temuan,
   tingkat (kritis/sedang/ringan), saran perbaikan, status.
3. Kirim daftar temuan ke pemilik bab terkait lewat `progress/handoff/` atau pesan manusia.
4. Setelah perbaikan, verifikasi ulang dan tandai status.

**Output:** `docs/review/laporan_review.md`, `progress/T-27_review-laporan.md`.

**DoD:**
- [ ] Setiap temuan punya lokasi spesifik.
- [ ] Minimal 10 temuan diperiksa (bukan "sudah bagus semua" tanpa bukti).
- [ ] Temuan kritis sudah diperbaiki atau dieskalasi ke ketua.
- [ ] Tidak ada file laporan yang diedit reviewer.

**File yang boleh diubah:** `docs/review/laporan_review.md`, `progress/handoff/`.

---

### T-28 — Review silang kode dan reproduksibilitas

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-19 (jika dikerjakan), T-14 selesai |
| **Estimasi** | 2 jam |

**Tujuan:** membuktikan kode berjalan dari nol dan tidak bocor.

**Langkah:**
1. Di lingkungan bersih: `pip install -r requirements.txt`, lalu jalankan ketiga notebook
   **Run All** dan `python src/features.py`.
2. Periksa daftar fitur terhadap `AGENTS.md` Bagian 9 (tidak ada fitur terlarang).
3. Periksa `random_state=42`, urutan data, pipeline, dan output yang dihasilkan.
4. Cek tidak ada kredensial/data pribadi di repo (`git grep -i "password\|token\|kaggle.json"`).
5. Tulis `docs/review/kode_review.md` dengan bukti perintah + hasil, temuan, dan status.

**Output:** `docs/review/kode_review.md`, `progress/T-28_review-kode.md`.

**DoD:**
- [ ] Run All berhasil dari awal sampai akhir (output disalin).
- [ ] Tidak ada fitur terlarang.
- [ ] Hasil dua kali run sama.
- [ ] Temuan kritis diperbaiki oleh pemilik file (bukan reviewer).

**File yang boleh diubah:** `docs/review/kode_review.md`, `progress/handoff/`.

---

## FASE 8 — Presentasi dan pengumpulan

### T-29 — Slide presentasi 10 menit

| | |
|---|---|
| **Pemilik** | Alfa Julyana |
| **Prasyarat** | T-24, T-26 selesai |
| **Estimasi** | 3 jam |

**Tujuan:** menyiapkan presentasi 10 menit + demo langsung sesuai Bab 14.5.

**Langkah:**
1. Buat `reports/slides/presentasi_final.pdf` (atau `.pptx` + PDF) mengikuti alokasi waktu
   Bab 14.5: masalah, EDA, metode & anti-leakage, tuning & hasil, demo, analisis, kesimpulan.
2. Tulis `docs/rencana_presentasi.md`: pembagian menit per anggota (semua 5 bicara),
   siapa menjalankan demo, dan jawaban cadangan.
3. Sertakan 2–3 slide cadangan untuk tanya jawab (metrik, kebocoran, keterbatasan).
4. Latihan dengan timer; catat durasi nyata.

**Output:** `reports/slides/presentasi_final.pdf`, `docs/rencana_presentasi.md`,
`progress/T-29_slide.md`.

**DoD:**
- [ ] Durasi latihan ≤ 10 menit (catat angka).
- [ ] Semua anggota punya bagian bicara.
- [ ] Demo langsung dijadwalkan (bukan tangkapan layar).
- [ ] Slide tidak penuh teks; angka penting terlihat.

**File yang boleh diubah:** `reports/slides/presentasi_final.*`, `docs/rencana_presentasi.md`.

---

### T-30 — Latihan tanya jawab

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-29 selesai |
| **Estimasi** | 2 jam |

**Tujuan:** memastikan setiap anggota bisa menjelaskan keputusan teknis tanpa membaca.

**Langkah:**
1. Tulis `docs/latihan_qa.md` berisi 10 pertanyaan Bab 14.5 + 10 pertanyaan tambahan
   (fitur, split, metrik, overfitting, etika AI).
2. Isi jawaban dengan angka nyata dari `reports/`.
3. Bagikan minimal 2 pertanyaan per anggota; catat siapa menjawab apa.
4. Simulasikan tanya jawab; catat pertanyaan yang belum bisa dijawab dan tindak lanjutnya.

**Output:** `docs/latihan_qa.md`, `progress/T-30_latihan-qa.md`.

**DoD:**
- [ ] 20 pertanyaan dengan jawaban ringkas dan benar.
- [ ] Setiap anggota punya minimal 2 pertanyaan.
- [ ] Angka di jawaban bisa dilacak ke file hasil.
- [ ] Ada catatan sesi latihan (tanggal, penguji, nilai diri 1–5).

**File yang boleh diubah:** `docs/latihan_qa.md`.

---

### T-31 — Paket ZIP final dan pengumpulan LMS

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-26, T-27, T-28, T-29, T-30 selesai; lembar AI & kontribusi ditandatangani |
| **Estimasi** | 2 jam |

**Tujuan:** mengumpulkan paket sesuai ketentuan Bagian 12 soal.

**Langkah:**
1. Isi final `docs/lembar_ai.md` dari log AI semua anggota; cetak, tanda tangani manusia,
   pindai ke `reports/laporan/lampiran_ai.pdf`.
2. Isi `docs/lembar_kontribusi.md` (persentase + penilaian sejawat); tanda tangan; pindai.
3. Susun paket di `dist/`:
   `PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.zip` berisi laporan PDF, notebook/kode,
   dataset (atau `data/README_data.md` + tautan bila lisensi tidak mengizinkan), README,
   requirements, lembar AI, lembar kontribusi.
4. Uji zip: ekstrak ke folder sementara, jalankan sesuai README.
5. Unggah ke LMS oleh ketua; simpan bukti `docs/bukti/pengumpulan_YYYYMMDD.png`.
6. Perbarui README (bagian status akhir) dan progress doc.

**Output:**
- `dist/PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.zip`.
- `reports/laporan/lampiran_ai.pdf`, `reports/laporan/lampiran_kontribusi.pdf`.
- `docs/bukti/pengumpulan_YYYYMMDD.png`.
- `progress/T-31_pengumpulan.md`.

**DoD:**
- [ ] Nama ZIP sesuai format soal.
- [ ] Ekstrak + jalankan ulang berhasil (output disalin).
- [ ] Tidak ada `.venv/`, `.git/`, kredensial, atau data pribadi di ZIP.
- [ ] Lembar AI dan kontribusi ada dan ditandatangani.
- [ ] Bukti unggah LMS tersimpan.
- [ ] Tidak ada `git push` yang dilakukan agent.

**File yang boleh diubah:** `dist/`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md`,
`reports/laporan/lampiran_*`, `docs/bukti/`, `README.md` (bagian status akhir).
