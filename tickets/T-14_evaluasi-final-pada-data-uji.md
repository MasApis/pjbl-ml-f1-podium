> Kembali ke [indeks ticket](README.md).
> Pemilik: **Azizul Rizki Mahadi**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-14 — Evaluasi final pada data uji

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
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
