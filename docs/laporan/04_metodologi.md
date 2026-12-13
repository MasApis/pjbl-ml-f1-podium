# BAB IV METODOLOGI

## 4.1 Rekayasa Fitur dan Pencegahan Kebocoran

Fitur riwayat dihitung dari seluruh riwayat sebelum filter era, lalu data dibatasi pada 2014–2020. Dengan cara ini balapan awal 2014 tetap dapat memakai riwayat akhir 2013. Setiap fitur form memakai shift satu, sehingga hasil balapan yang sedang diprediksi tidak ikut dihitung. Untuk performa tim, hasil kedua pembalap diagregasi per balapan terlebih dahulu. Langkah ini mencegah hasil rekan setim pada balapan yang sama bocor ke baris pembalap lain.

Kolom position, positionOrder, points, laps, time, milliseconds, fastestLap, rank, statusId, dan klasemen setelah balapan dilarang menjadi fitur. PositionOrder hanya dipakai untuk membentuk target. Tahun tidak dipakai sebagai fitur karena data uji berisi tahun yang belum pernah dilihat model. Identitas pembalap tidak dipakai agar model tidak sekadar menghafal individu dan agar atribut pribadi tidak disalahgunakan.

## 4.2 Pra-pemrosesan

Nilai kosong berformat \N dibaca sebagai nilai hilang. Grid nol diganti 21. Driver_form dan constructor_form yang kosong diimputasi median. Nama tim dan sirkuit diubah dengan one-hot encoding dan kategori yang belum dikenal pada data uji diabaikan secara aman. StandardScaler hanya dipasang pada jalur Logistic Regression karena model linear peka terhadap skala, sedangkan Decision Tree membagi berdasarkan ambang sehingga tidak memerlukan penskalaan. Seluruh pra-pemrosesan berada di dalam Pipeline.

## 4.3 Pembagian Data dan Validasi

Data tidak diacak. Data latih adalah musim 2014–2018 sebanyak 2.067 baris dan data uji adalah musim 2019–2020 sebanyak 760 baris. Pembagian berurutan waktu meniru penggunaan nyata: model belajar dari masa lalu dan diuji pada musim berikutnya. Penyetelan hiperparameter memakai TimeSeriesSplit empat lipatan di dalam data latih. Data uji tidak digunakan untuk memilih parameter.

## 4.4 Pelatihan dan Penyetelan

Tiga model dilatih: Dummy classifier, Logistic Regression, dan Decision Tree. Kelas podium diberi bobot seimbang pada dua model terakhir agar kelas minoritas tidak diabaikan. Grid search Decision Tree mencoba max_depth 3, 4, 5, 6, 8, 10, dan tanpa batas; min_samples_leaf 1, 5, 10, 20, dan 50; criterion Gini dan entropy; serta ccp_alpha 0, 0,001, dan 0,005. Total terdapat 210 kombinasi. Logistic Regression menyetel C pada 0,01, 0,1, 1, 10, dan 100. Metrik seleksi adalah ROC-AUC validasi silang.

## 4.5 Evaluasi dan Nilai Tambah

Evaluasi final pada data uji melaporkan akurasi, precision, recall, F1, ROC-AUC, confusion matrix, kurva ROC, dan kurva precision–recall. Analisis dilanjutkan dengan feature importance, visualisasi pohon, aturan pohon, dan pemeriksaan false positive serta false negative. Sebagai nilai tambah, kelompok mengimplementasikan inti Decision Tree dari nol untuk fitur numerik, menyimpan model final dengan joblib, dan membuat demo Streamlit yang dapat dijalankan langsung.
