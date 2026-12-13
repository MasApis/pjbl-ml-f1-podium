# BAB V HASIL DAN PEMBAHASAN

## 5.1 Hasil Penyetelan

Parameter Decision Tree terbaik adalah criterion entropy, max_depth 5, min_samples_leaf 50, dan ccp_alpha 0. ROC-AUC validasi silangnya 0,9412. Kedalaman lima dan daun minimum lima puluh menunjukkan pohon yang relatif ringkas lebih baik daripada pohon yang sangat dalam. Parameter tersebut memaksa setiap daun mewakili pola yang cukup umum, bukan satu kejadian balapan tertentu.

Logistic Regression terbaik memakai C sebesar 0,1 dengan ROC-AUC validasi silang 0,9441. Hasil ini menunjukkan hubungan fitur dengan podium cukup kuat dan sebagian besar dapat ditangkap model linear. Dengan demikian, Decision Tree tidak otomatis unggul hanya karena lebih fleksibel.

## 5.2 Evaluasi Data Uji

Pada data uji 2019–2020, Dummy classifier memperoleh akurasi 0,8500, precision 0, recall 0, F1 0, dan ROC-AUC 0,5000. Logistic Regression memperoleh akurasi 0,8763, precision 0,5562, recall 0,8684, F1 0,6781, dan ROC-AUC 0,9253. Decision Tree memperoleh akurasi 0,8579, precision 0,5153, recall 0,8860, F1 0,6516, dan ROC-AUC 0,9287.

Decision Tree memenuhi target utama secara jujur tetapi tidak menang di semua metrik. ROC-AUC-nya sedikit lebih tinggi daripada Logistic Regression, yang berarti urutan peluang podiumnya sedikit lebih baik. Namun F1-nya lebih rendah karena precision-nya lebih kecil. Dengan ambang 0,5, pohon lebih berani menebak podium: recall-nya tinggi, tetapi false positive-nya lebih banyak.

Confusion matrix Decision Tree adalah 551 true negative, 95 false positive, 13 false negative, dan 101 true positive. Dari 114 podium sebenarnya, model menemukan 101. Sebaliknya, dari 196 tebakan podium, 95 ternyata tidak naik podium. Kompromi ini dapat diterima jika tujuan pengguna adalah menyaring kandidat podium, tetapi kurang baik jika setiap tebakan podium harus sangat meyakinkan.

ROC-AUC data latih Decision Tree adalah 0,9490 dan data uji 0,9287. Selisihnya tidak menunjukkan overfitting yang parah, apalagi parameter daun minimum cukup besar. Nilai AUC yang tinggi juga tidak dicurigai sebagai kebocoran karena fitur hasil balapan dibuang, fitur riwayat digeser satu balapan, pra-pemrosesan berada di Pipeline, dan split dilakukan berurutan waktu.

## 5.3 Fitur Terpenting dan Aturan Pohon

Constructor_form mempunyai feature importance 0,7373, diikuti grid sebesar 0,2330 dan driver_form sebesar 0,0128. Fitur sirkuit dan nama tim tertentu hanya memberi tambahan kecil setelah performa tim dan posisi start diketahui. Hasil ini selaras dengan eksplorasi data: kekuatan tim pada era hybrid sangat menentukan, lalu posisi start memperhalus peluang.

Importance tidak boleh dibaca sebagai sebab-akibat. Constructor_form tinggi tidak secara langsung menyebabkan podium; nilai itu merangkum kekuatan mobil, strategi, keandalan, dan kualitas pembalap tim pada balapan sebelumnya. Demikian pula grid yang baik adalah hasil kualifikasi dan kekuatan paket mobil-pembalap. Model menangkap pola gabungan tersebut.

## 5.4 Analisis Kesalahan

Tiga belas false negative mempunyai median grid 8. Contohnya Daniil Kvyat start ke-14 dan naik podium di Jerman 2019, Carlos Sainz start ke-20 dan naik podium di Brasil 2019, serta Pierre Gasly start ke-10 dan menang di Italia 2020. Balapan seperti itu dipengaruhi insiden, penalti, safety car, dan strategi yang tidak tersedia sebagai fitur sebelum balapan. Model yang hanya membaca kekuatan awal memang wajar melewatkan kejutan tersebut.

False positive terkonsentrasi pada Ferrari sebanyak 27, Red Bull 20, dan Mercedes 19. Median grid false positive adalah 4. Artinya model sering menebak podium untuk pembalap tim kuat yang start di depan, tetapi hasil akhir hanya menyediakan tiga tempat. Ketika beberapa kandidat kuat berlomba bersamaan, sebagian pasti menjadi false positive walaupun peluang awalnya memang tinggi.

## 5.5 Implementasi dari Nol dan Demo

Decision Tree dari nol yang hanya memakai tiga fitur numerik memperoleh ROC-AUC 0,9170 dan F1 0,7149. Pembanding scikit-learn dengan fitur numerik yang sama memperoleh ROC-AUC 0,9108 dan F1 yang sama. Perbedaan kecil berasal dari kandidat ambang kuantil pada implementasi kelompok dan pencarian ambang pustaka. Hasil ini menunjukkan inti pemisahan Gini yang dibuat kelompok bekerja, walaupun model final tetap memakai seluruh fitur kategorik dan numerik.

Model final disimpan sebagai berkas joblib dan dihubungkan ke demo Streamlit. Pengguna memasukkan posisi start, performa pembalap, performa tim, tim, dan sirkuit, lalu menerima peluang podium dan kelas prediksi. Demo memakai model yang sama dengan evaluasi, bukan angka contoh yang ditulis manual.
