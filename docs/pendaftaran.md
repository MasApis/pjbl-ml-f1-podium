# Pendaftaran Metode dan Dataset (Lampiran A)

> Diisi pada T-04, dikirim lewat Google Form dan Google Classroom. Angka baris/fitur
> **wajib** berasal dari `docs/angka_formulir.md`.

| Isian | Nilai |
|---|---|
| Nama kelompok / nomor | `[No]` |
| Kelas | `[Kelas]` |
| Ketua kelompok (nama, NIM) | Abdul Hafidz / `[NIM]` |
| Anggota (nama, NIM) | Muhammad Al Fikri Akbar / `[NIM]`; Azizul Rizki Mahadi / `[NIM]` |
| Metode utama | Decision Tree |
| Metode baseline | Logistic Regression + Dummy classifier |
| Jenis tugas | Klasifikasi biner (podium / bukan podium) |
| Judul dan topik kasus | Prediksi peluang pembalap naik podium F1 berdasarkan posisi start dan karakteristik sirkuit |
| Nama dataset | Formula 1 World Championship (1950–2020) |
| Sumber (tautan) | https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020 (version 10, snapshot 1950–2020) |
| Lisensi | CC0: Public Domain (https://creativecommons.org/publicdomain/zero/1.0/) |
| Jumlah baris | 2827 (era hybrid 2014–2020) |
| Jumlah fitur | 5 (`grid`, `driver_form`, `constructor_form`, `constructor`, `circuitId`) |
| Variabel target | `podium` (1 jika `positionOrder <= 3`) |
| Alasan pemilihan metode dan dataset | Decision Tree dipilih karena mampu menangani hubungan antar fitur yang tidak linear, mudah dijelaskan lewat aturan if-then sehingga cocok untuk tugas klasifikasi biner yang harus bisa dipertanggungjawabkan, dan tidak mensyaratkan skala fitur. Dataset Formula 1 World Championship dipilih karena bersifat publik dengan lisensi CC0, tersedia lengkap sejak 1950 sehingga cukup baris untuk era hybrid 2014–2020 (2.827 baris, di atas syarat minimal 500), dan memuat kolom posisi start serta identitas sirkuit yang relevan untuk memprediksi peluang naik podium. Kombinasi keduanya memungkinkan model yang transparan dan dapat direproduksi dengan data yang jelas sumbernya. |
| Tanggal dan waktu pengiriman | `[diisi manusia saat form dikirim]` |

## Status alokasi

| Isian | Nilai |
|---|---|
| Status | menunggu (belum dikirim — form dikirim manusia, lihat tindak lanjut) |
| Metode disetujui | `[isi]` |
| Catatan dosen | `[isi]` |
| Bukti | `docs/bukti/pendaftaran_YYYYMMDD.png` |
