# 01 — Perumusan Masalah, Tujuan, dan Metrik Keberhasilan

> Ticket T-05. Pemilik: Abdul Hafidz. Metrik ditetapkan **sebelum** eksperimen dan
> tidak diubah setelah melihat hasil (lihat `AGENTS.md` Bagian 9 dan modul Bab 4.1).

## 1. Latar belakang

Hasil sebuah balapan Formula 1 dipengaruhi banyak faktor, tetapi sebagian informasi
sudah tersedia **sebelum** balapan dimulai: dari posisi berapa pembalap start, dari tim
mana, di sirkuit apa, dan seberapa baik performa pembalap serta timnya pada beberapa
balapan terakhir. Dari informasi yang tersedia sebelum balapan itu, model Decision Tree
memprediksi satu hal: apakah pembalap akan finis di posisi 1–3 (naik podium) atau tidak.

Analis balapan, pembuat konten statistik, dan penggemar membutuhkan estimasi peluang
podium yang **terukur** dan dapat dipertanggungjawabkan, bukan sekadar tebakan. Karena
keluaran model harus bisa dijelaskan, Decision Tree dipilih sebagai metode utama: aturan
keputusannya berupa if-then yang mudah dibaca, dan tidak mensyaratkan penskalaan fitur.

## 2. Rumusan masalah

Seberapa akurat Decision Tree memprediksi finis podium pembalap pada era hybrid
(2014–2020) berdasarkan posisi start, tim, sirkuit, dan performa terkini, **dibandingkan**
dengan Logistic Regression dan Dummy classifier?

Rumusan ini dapat dijawab dengan angka pada data uji 2019–2020 (ROC-AUC dan F1 kelas
podium), bukan pertanyaan filosofis.

## 3. Siapa yang membutuhkan

- Analis balapan dan pembuat konten statistik yang butuh estimasi peluang podium.
- Penggemar F1 yang ingin memahami faktor yang paling menentukan finis podium.
- Untuk tugas PjBL ini: latihan menerapkan klasifikasi biner secara benar, tanpa
  kebocoran data, dan dapat direproduksi.

## 4. Tujuan

1. Membangun model klasifikasi biner `podium` (1 jika `positionOrder <= 3`, selain itu 0)
   menggunakan Decision Tree pada data era hybrid 2014–2020.
2. Membandingkan performa Decision Tree dengan baseline Logistic Regression dan Dummy
   classifier pada data uji yang sama.
3. Mengidentifikasi fitur yang paling berpengaruh terhadap prediksi podium.
4. Menilai keterbatasan model secara jujur (tanpa menaikkan skor dengan cara yang tidak
   sah).

## 5. Metrik keberhasilan (ditetapkan di awal)

Metrik utama pada **data uji 2019–2020**:

- **ROC-AUC** dan **F1 kelas podium** Decision Tree harus **lebih baik daripada Dummy
  classifier** dan **setidaknya sebanding atau lebih baik daripada Logistic Regression**.
- Tidak ada **kebocoran data** (fitur terlarang tidak dipakai; semua pra-pemrosesan
  di-`fit` hanya pada data latih).
- Hasil **dapat direproduksi** (`random_state=42`, split berurutan waktu, semua angka
  berasal dari file output yang bisa dibuka ulang).

Metrik pendukung: precision, recall, confusion matrix, dan kurva PR. Metrik utama
(ROC-AUC dan F1 podium) **tidak diubah** setelah melihat hasil — kalau hasil kurang baik,
dilaporkan apa adanya dengan analisis yang tepat.

## 6. Non-goals (yang tidak termasuk ruang lingkup)

Yang **tidak termasuk ruang lingkup** proyek ini:

- Memprediksi **urutan finis lengkap** atau selisih waktu antar pembalap (bukan tugas
  klasifikasi biner podium).
- Memakai fitur yang baru diketahui **setelah** balapan (posisi finis, poin, lap, waktu,
  status, klasemen) — semua itu fitur terlarang karena membocorkan hasil.
- Mengubah metode, dataset, atau rentang tahun dari yang sudah disepakati.
- Klaim kausalitas ("fitur X menyebabkan podium"); model hanya menangkap pola korelasi.
- Generalisasi ke era atau regulasi lain di luar 2014–2020.

## 7. Ruang lingkup

| Aspek | Nilai |
|---|---|
| Jenis tugas | Klasifikasi biner |
| Target | `podium = 1` jika `positionOrder <= 3`, selain itu `0` |
| Dataset | Formula 1 World Championship (1950–2020), Kaggle, lisensi CC0 |
| Data utama | Era hybrid 2014–2020 (2.827 baris; proporsi podium 0,1464) |
| Fitur | `grid`, `driver_form`, `constructor_form`, `constructor`, `circuitId` |
| Split | Latih 2014–2018, uji 2019–2020 (berurutan waktu) |
| Validasi tuning | `TimeSeriesSplit` pada data latih saja |
| Metode utama | Decision Tree |
| Baseline | Logistic Regression + Dummy classifier |
| Seed | `random_state=42` |

Sumber angka: `docs/angka_formulir.md` (dihitung pada T-02/T-03 dari snapshot Kaggle
version 10). Batasan era 2014–2020, data uji 2019–2020, dan hanya fitur yang tersedia
sebelum balapan berlaku ketat.