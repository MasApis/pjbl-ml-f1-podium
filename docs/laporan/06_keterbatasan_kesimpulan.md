# BAB VI KETERBATASAN, KESIMPULAN, DAN SARAN

## 6.1 Keterbatasan

Pertama, fitur belum mencakup cuaca, strategi ban, safety car, kecelakaan, penalti, pembaruan mobil, dan keandalan mesin. Faktor-faktor tersebut menjelaskan sebagian false negative dan false positive. Kedua, era 2014–2020 didominasi Mercedes sehingga model sangat bergantung pada constructor_form dan mungkin kurang berpindah ke era dengan peta kekuatan berbeda. Ketiga, data uji hanya dua musim dan musim 2020 tidak biasa karena pandemi serta kalender yang berubah. Keempat, sirkuit baru pada data uji tidak dikenali sebagai kategori yang pernah dilatih. Kelima, kelas podium tidak seimbang sehingga hasil pada ambang 0,5 sensitif terhadap pilihan precision dan recall. Terakhir, satu Decision Tree tetap tidak stabil dibandingkan metode ansambel.

## 6.2 Kesimpulan

Decision Tree dapat memprediksi peluang podium pembalap era hybrid dengan ROC-AUC 0,9287 pada data uji 2019–2020. Model menemukan 101 dari 114 podium sebenarnya dengan recall 0,8860, tetapi precision 0,5153 menunjukkan banyak tebakan podium yang tidak terwujud. Dibandingkan Dummy, model jelas memberi nilai tambah. Dibandingkan Logistic Regression, Decision Tree sedikit unggul pada ROC-AUC tetapi kalah pada F1, akurasi, dan precision. Kesimpulan yang tepat bukan bahwa pohon selalu lebih baik, melainkan pohon memberi urutan peluang yang kuat dan aturan yang mudah dijelaskan dengan kompromi false positive yang lebih besar.

Fitur terpenting adalah performa tim pada lima balapan sebelumnya, diikuti posisi start. Temuan ini menjawab tujuan identifikasi faktor: kekuatan tim terkini adalah sinyal utama, sedangkan posisi start menjadi penyaring berikutnya. Keterbatasan utama berasal dari kejadian balapan yang tidak dapat diketahui sebelum start dan dominasi satu tim pada era data.

## 6.3 Saran

Pengembangan berikutnya dapat menambahkan posisi kualifikasi secara hati-hati, cuaca, karakteristik sirkuit yang lebih kaya, dan performa relatif terhadap rekan setim. Evaluasi dapat diperluas ke lebih banyak musim dan memakai interval ketidakpastian. Random Forest atau Gradient Boosting dapat dicoba sebagai pembanding pengembangan, tetapi metode utama proyek ini tetap Decision Tree. Ambang keputusan juga dapat dipilih berdasarkan kebutuhan pengguna, misalnya ambang lebih tinggi untuk precision atau lebih rendah untuk recall, dengan syarat ambang dipilih dari data validasi, bukan data uji.
