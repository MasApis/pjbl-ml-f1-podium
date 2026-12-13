# BAB III DESKRIPSI DAN EKSPLORASI DATA

## 3.1 Sumber Dataset

Dataset berasal dari Formula 1 World Championship di Kaggle, snapshot version 10, berlisensi CC0: Public Domain, dan diakses pada 2 Desember 2026. Sumber aslinya adalah data Ergast. Kelompok memakai enam berkas: results, races, constructors, circuits, drivers, dan qualifying, tetapi fitur model hanya berasal dari hasil balapan, jadwal balapan, tim, dan sirkuit. Atribut pribadi pembalap seperti tanggal lahir dan kewarganegaraan tidak dipakai sebagai fitur.

Data dibatasi pada 2014–2020 karena Formula 1 memasuki era mesin hybrid V6 turbo pada 2014. Pembatasan ini membuat regulasi teknis lebih homogen dibandingkan memakai seluruh data sejak 1950. Konsekuensinya, kesimpulan hanya berlaku untuk era tersebut dan tidak otomatis berlaku pada regulasi berikutnya.

## 3.2 Struktur dan Data Dictionary

Satu baris mewakili satu pembalap pada satu balapan. Setelah penggabungan dan filter era, terdapat 2.827 baris dari 138 balapan, 48 pembalap, 17 tim, dan 27 sirkuit. Target podium bernilai satu untuk finis posisi satu sampai tiga dan nol untuk hasil lainnya. Terdapat 414 baris podium dan 2.413 baris bukan podium.

Fitur grid adalah posisi start, dengan nilai nol pada data asli yang berarti start dari pit lane diganti 21. Fitur driver_form adalah rasio podium pembalap pada lima balapan sebelumnya. Fitur constructor_form adalah rasio podium tim pada lima balapan sebelumnya setelah hasil tim diagregasi per balapan. Fitur constructor adalah nama tim dan circuitId adalah identitas sirkuit. Kelima fitur tersebut tersedia sebelum balapan dimulai.

## 3.3 Temuan Eksplorasi

Kelas podium hanya 14,64%, sehingga data tidak seimbang. Akurasi model yang selalu menebak bukan podium adalah sekitar 85%, tetapi recall podiumnya nol. Oleh karena itu evaluasi menekankan ROC-AUC, F1, precision, dan recall.

Posisi start berhubungan kuat dengan podium. Start dari pole position menghasilkan podium pada 82,61% baris, start lima besar pada 51,67%, dan start di luar sepuluh besar hanya 0,90%. Pola ini masuk akal karena pembalap di depan tidak perlu menyalip banyak mobil dan lebih kecil kemungkinan terjebak insiden di kelompok tengah.

Kekuatan tim juga sangat terlihat. Mercedes mencapai podium pada 204 dari 276 baris atau 73,91%. Angka ini menunjukkan dominasi satu tim pada era hybrid. Bagi pemodelan, fitur performa tim diperkirakan penting, tetapi dominasi tersebut juga menjadi keterbatasan generalisasi.

Korelasi numerik dengan target adalah 0,621 untuk constructor_form, 0,610 untuk driver_form, dan −0,520 untuk grid. Tanda negatif grid berarti angka posisi start yang lebih kecil berkaitan dengan peluang podium yang lebih besar. Korelasi tidak membuktikan sebab-akibat karena posisi start, kekuatan mobil, dan kualitas pembalap saling berkaitan.

Nilai kosong hanya terdapat pada driver_form sebanyak 27 baris dan constructor_form sebanyak 8 baris. Kekosongan terutama muncul ketika riwayat sebelumnya belum tersedia. Baris tersebut tidak dibuang; nilainya diimputasi median yang dipelajari dari data latih di dalam Pipeline. Grid 21 bukan pencilan yang dibuang karena nilai itu mempunyai arti nyata sebagai start dari pit lane.
