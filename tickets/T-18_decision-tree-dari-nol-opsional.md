> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-18 — Decision Tree dari nol (opsional)

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-12 selesai |
| **Estimasi** | 3–4 jam |

**Tujuan:** nilai tambah implementasi inti algoritma dari nol sebagai pembanding.

**Langkah:**
1. Buat `src/from_scratch_tree.py`: `gini`, `best_split`, `build`, `predict_one` tanpa
   memakai `DecisionTreeClassifier`.
2. Bandingkan AUC dari nol vs scikit-learn pada fitur numerik yang sama
   (`grid`, `driver_form`, `constructor_form`), `max_depth=3`, `min_samples_leaf=10`.
3. Simpan hasil ke `reports/tables/from_scratch_vs_sklearn.csv`.
4. Tulis `docs/from_scratch.md`: cara kerja, perbedaan hasil, dan penyebabnya (penanganan
   ambang/seri).

**Output:**
- `src/from_scratch_tree.py` (bisa dijalankan: `python src/from_scratch_tree.py`).
- `reports/tables/from_scratch_vs_sklearn.csv`.
- `docs/from_scratch.md`.
- `progress/T-18_decision-tree-dari-nol.md`.

**DoD:**
- [ ] Skrip berjalan tanpa error dan mencetak dua AUC.
- [ ] Implementasi tidak memanggil model pohon scikit-learn.
- [ ] Selisih hasil dijelaskan, tidak disembunyikan.
- [ ] Ada self-check `gini([0, 0]) == 0` dan `gini([0, 1]) == 0.5`.

**File yang boleh diubah:** `src/from_scratch_tree.py`,
`reports/tables/from_scratch_vs_sklearn.csv`, `docs/from_scratch.md`.
