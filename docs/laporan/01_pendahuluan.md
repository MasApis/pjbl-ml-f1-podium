# BAB I PENDAHULUAN

## 1.1 Latar Belakang

Hasil balapan Formula 1 tidak ditentukan sebelum lampu start padam. Kecelakaan, strategi ban, safety car, cuaca, dan kegagalan mekanis dapat mengubah urutan dalam sekejap. Namun bukan berarti hasil balapan sepenuhnya acak. Sebelum balapan dimulai, pengamat sudah mengetahui posisi start setiap pembalap, tim yang dibelanya, karakter sirkuit, dan performa pembalap serta tim pada balapan-balapan terakhir. Informasi awal tersebut membentuk peluang: pembalap yang start di depan dengan mobil yang sedang kuat jelas mempunyai kesempatan podium lebih besar daripada pembalap yang start di belakang dengan tim papan bawah.

Proyek ini mengubah intuisi tersebut menjadi pertanyaan yang dapat diuji. Dengan data balapan era hybrid 2014–2020, kelompok membangun model Decision Tree untuk memperkirakan peluang seorang pembalap finis di posisi satu sampai tiga. Decision Tree dipilih bukan semata-mata karena tersedia di pustaka, melainkan karena cara kerjanya dapat dijelaskan sebagai rangkaian pertanyaan jika–maka. Sifat itu penting untuk tugas pembelajaran: model tidak hanya menghasilkan angka, tetapi juga memperlihatkan alasan pembagian datanya.

Agar kesimpulan tidak berlebihan, Decision Tree dibandingkan dengan Dummy classifier yang selalu menebak bukan podium dan Logistic Regression sebagai baseline linear. Perbandingan ini penting karena kelas podium hanya 14,64% dari data. Model yang selalu menebak bukan podium tampak akurat, tetapi sama sekali tidak berguna untuk menemukan kandidat podium.

## 1.2 Rumusan Masalah

Seberapa akurat Decision Tree memprediksi finis podium pembalap Formula 1 pada era hybrid 2014–2020 berdasarkan posisi start, tim, sirkuit, dan performa terkini, dibandingkan dengan Logistic Regression dan Dummy classifier?

## 1.3 Tujuan

Tujuan proyek ini adalah membangun model klasifikasi biner podium menggunakan Decision Tree, membandingkan performanya dengan baseline pada data uji yang sama, mengidentifikasi fitur yang paling berpengaruh terhadap prediksi, dan menilai keterbatasan model secara jujur.

## 1.4 Metrik Keberhasilan

Metrik utama yang ditetapkan sebelum eksperimen adalah ROC-AUC dan F1 kelas podium pada data uji 2019–2020. Model diharapkan lebih baik daripada Dummy classifier dan setidaknya sebanding dengan Logistic Regression. Selain angka, keberhasilan proses mensyaratkan tidak adanya kebocoran data, hasil yang dapat direproduksi dengan random_state 42, dan kemampuan setiap anggota menjelaskan seluruh alur.
