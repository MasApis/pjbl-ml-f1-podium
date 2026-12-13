# Proposal PjBL Machine Learning

## Prediksi Peluang Pembalap Naik Podium Formula 1 Berdasarkan Posisi Start dan Karakteristik Sirkuit dengan Decision Tree

Kelompok HDP, Rombel A. Dosen pengampu: Marisha Pertiwi, S.Tr.Kom., M.Kom.

| Nama | NIM | Peran |
|---|---|---|
| Abdul Hafidz | 2401020051 | Ketua |
| Muhammad Al Fikri Akbar | 2401020031 | Anggota |
| Azizul Rizki Mahadi | 2401020022 | Anggota |
| Farhan Dwi Saputra | 2401020013 | Anggota |
| Alfa Julyana | 2401020007 | Anggota |

## 1. Latar Belakang dan Rumusan Masalah

Sebelum balapan Formula 1 dimulai, beberapa informasi sudah tersedia: posisi start pembalap, timnya, sirkuit yang digunakan, serta performa pembalap dan tim pada balapan-balapan sebelumnya. Informasi tersebut belum menentukan hasil, tetapi dapat dipakai untuk memperkirakan peluang finis di posisi satu sampai tiga. Estimasi yang terukur berguna bagi analis balapan, pembuat konten statistik, dan penggemar yang ingin memahami faktor yang berkaitan dengan peluang podium, bukan sekadar menebak berdasarkan nama besar tim.

Rumusan masalah proyek ini adalah: seberapa akurat Decision Tree memprediksi finis podium pembalap pada era hybrid 2014–2020 berdasarkan posisi start, tim, sirkuit, dan performa terkini, dibandingkan dengan Logistic Regression dan Dummy classifier? Pertanyaan ini dijawab dengan angka pada data uji 2019–2020 yang tidak dipakai untuk memilih hiperparameter.

## 2. Tujuan dan Metrik Keberhasilan

Tujuan proyek adalah membangun model klasifikasi biner podium dengan Decision Tree, membandingkannya dengan dua baseline pada data uji yang sama, mengidentifikasi fitur yang paling berpengaruh, dan menilai keterbatasan model secara jujur. Metrik utama ditetapkan sebelum eksperimen, yaitu ROC-AUC dan F1 kelas podium. Model diharapkan mengalahkan Dummy classifier dan setidaknya sebanding dengan Logistic Regression. Syarat prosesnya sama penting: tidak ada kebocoran data, seluruh angka dapat direproduksi, dan setiap anggota dapat menjelaskan alur proyek.

## 3. Landasan Teori Ringkas

Decision Tree membagi data berulang kali dengan pertanyaan jika–maka. Setiap pemisahan dipilih karena menurunkan ketidakmurnian Gini atau entropy paling besar, sehingga cabang hasil pemisahan makin didominasi kelas podium atau bukan podium. Daun pohon menyimpan proporsi podium sebagai peluang prediksi. Kedalaman pohon dan jumlah minimum contoh pada daun dibatasi agar model tidak menghafal data latih. Metode ini dipilih karena aturannya dapat dibaca manusia, menangani fitur numerik dan kategorik, dan tidak memerlukan penskalaan.

Dummy classifier selalu menebak bukan podium dan menjadi batas bawah. Logistic Regression menjadi baseline linear yang menghasilkan peluang melalui fungsi sigmoid. Perbandingan ketiganya mencegah kesimpulan berlebihan: model utama harus menunjukkan nilai tambah terhadap tebakan kelas mayoritas dan terhadap model linear yang lebih sederhana.

## 4. Dataset

Dataset yang digunakan adalah Formula 1 World Championship dari Kaggle, snapshot version 10, berlisensi CC0, diakses pada 2 Desember 2026. Data dibatasi pada era mesin hybrid 2014–2020 agar regulasi teknisnya lebih homogen. Setelah penggabungan tabel hasil, balapan, tim, dan sirkuit, data analisis berisi 2.827 baris, yaitu satu baris untuk satu pembalap pada satu balapan, dengan 414 baris podium atau 14,64%.

Lima fitur input adalah `grid` untuk posisi start, `driver_form` untuk rasio podium pembalap pada lima balapan sebelumnya, `constructor_form` untuk rasio podium tim pada lima balapan sebelumnya, `constructor` untuk nama tim, dan `circuitId` untuk sirkuit. Target `podium` bernilai satu jika posisi finis satu sampai tiga. Kolom hasil balapan seperti posisi finis, poin, jumlah lap, waktu, fastest lap, dan status tidak dipakai karena baru diketahui setelah balapan dan akan membocorkan jawaban.

Eksplorasi awal menunjukkan hubungan yang masuk akal. Pembalap yang start dari pole position naik podium pada 82,61% baris, start lima besar pada 51,67%, sedangkan start di luar sepuluh besar hanya 0,90%. Mercedes mencapai podium pada 73,91% barisnya. Temuan ini sekaligus memberi peringatan bahwa model dapat sangat bergantung pada kekuatan tim pada era yang didominasi satu tim.

## 5. Rencana Metodologi

Fitur riwayat dihitung dengan `shift(1)` agar hanya balapan sebelumnya yang dilihat. Performa tim diagregasi per balapan terlebih dahulu supaya hasil rekan setim pada balapan yang sama tidak bocor. Grid bernilai nol, yang berarti start dari pit lane, diganti 21. Nilai form yang kosong diimputasi median, tim dan sirkuit di-one-hot, dan penskalaan hanya dipakai untuk Logistic Regression. Semua langkah pra-pemrosesan berada di dalam Pipeline sehingga statistiknya dipelajari hanya dari data latih.

Data dibagi berurutan waktu: latih 2014–2018 sebanyak 2.067 baris dan uji 2019–2020 sebanyak 760 baris. Penyetelan hiperparameter memakai grid search dengan TimeSeriesSplit empat lipatan pada data latih dan metrik seleksi ROC-AUC. Evaluasi final melaporkan akurasi, precision, recall, F1, ROC-AUC, confusion matrix, kurva ROC, dan kurva precision–recall. Analisis lanjutan mencakup feature importance, visualisasi pohon, analisis false positive dan false negative, keterbatasan, serta demo Streamlit.

## 6. Rencana Kerja dan Pembagian Tugas

Abdul Hafidz mengoordinasikan kelompok, pendaftaran, proposal, pendahuluan, pustaka, integrasi laporan, dan pengumpulan. Muhammad Al Fikri Akbar menangani fitur, split waktu, pipeline, pemodelan, tuning, metodologi, dan demo. Azizul Rizki Mahadi menangani dataset, EDA, evaluasi, bab data, review kode, dan slide. Farhan Dwi Saputra menangani teori Decision Tree, feature importance, implementasi pohon dari nol, bab landasan teori, dan review laporan. Alfa Julyana menangani teori baseline dan metrik, analisis kesalahan, keterbatasan dan kesimpulan, bab hasil, serta latihan tanya jawab. Pembagian ini adalah penanggung jawab utama; seluruh anggota tetap wajib memahami dan dapat menjalankan keseluruhan alur.

## Daftar Pustaka

Breiman, L., Friedman, J. H., Olshen, R. A., & Stone, C. J. (1984). Classification and regression trees. Wadsworth & Brooks/Cole.

Hastie, T., Tibshirani, R., & Friedman, J. (2009). The elements of statistical learning: Data mining, inference, and prediction (2nd ed.). Springer. https://doi.org/10.1007/978-0-387-84858-7

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, E. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.

Rao, R. (n.d.). Formula 1 World Championship (1950–2020) [Data set]. Kaggle. Diakses 2 Desember 2026, dari https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020/versions/10

scikit-learn developers. (n.d.). DecisionTreeClassifier. Diakses 13 Desember 2026, dari https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html

scikit-learn developers. (n.d.). TimeSeriesSplit. Diakses 13 Desember 2026, dari https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html
