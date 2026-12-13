# Latihan Tanya Jawab

| Pertanyaan | Jawaban inti |
|---|---|
| Mengapa Decision Tree? | Aturannya jika–maka, mudah dijelaskan, menangani fitur campuran, dan tidak butuh penskalaan. |
| Apa itu Gini/entropy? | Ukuran ketidakmurnian simpul; pemisahan dipilih jika menurunkan ketidakmurnian terbobot paling besar. |
| Mengapa akurasi tidak cukup? | Dummy berakurasi 0,8500 tetapi recall podium 0 karena kelas podium hanya 15% data uji. |
| Bagaimana mencegah kebocoran? | Buang fitur hasil balapan, shift(1) fitur riwayat, agregasi tim per balapan, Pipeline, split waktu, tuning tanpa data uji. |
| Mengapa split waktu? | Model belajar masa lalu dan diuji musim berikutnya, tidak mengintip masa depan. |
| Parameter final? | Entropy, max_depth 5, min_samples_leaf 50, ccp_alpha 0, class_weight balanced. |
| Fitur terpenting? | constructor_form 0,737 lalu grid 0,233; ini kontribusi model, bukan sebab-akibat. |
| Mengapa F1 kalah dari Logistic Regression? | Decision Tree lebih berani menebak podium: recall lebih tinggi, tetapi 95 false positive menurunkan precision dan F1. |
| Apa keterbatasannya? | Tidak ada cuaca/insiden/strategi, era didominasi Mercedes, data uji dua musim, pohon tunggal tidak stabil. |
| Bagian AI dan verifikasi? | Dideklarasikan di lembar AI; kode dan notebook dijalankan ulang, angka dicocokkan dengan tabel hasil. |
