> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-15 — Feature importance, visualisasi pohon, dan aturan

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-14 selesai |
| **Estimasi** | 2 jam |

**Tujuan:** menjelaskan mengapa model memprediksi demikian, dalam bahasa manusia.

**Langkah:**
1. Ambil 15 fitur terpenting dari DT tuned; simpan grafik
   `reports/figures/feature_importance.png` dan tabel `reports/tables/feature_importance.csv`.
2. Visualisasikan pohon `max_depth=3` ke `reports/figures/tree_depth3.png`; simpan aturan
   teks ke `reports/tables/tree_rules.txt`.
3. Terjemahkan 2–3 jalur pohon menjadi kalimat biasa (contoh pola di Bab 12.2).
4. Tulis `docs/analisis_fitur.md`: interpretasi importance, aturan, dan pengingat bahwa
   importance bukan sebab-akibat.

**Output:**
- `reports/figures/feature_importance.png`, `reports/figures/tree_depth3.png`.
- `reports/tables/feature_importance.csv`, `reports/tables/tree_rules.txt`.
- `docs/analisis_fitur.md`.
- `progress/T-15_analisis-fitur.md`.

**DoD:**
- [ ] Importance berasal dari model tuned, bukan model default.
- [ ] Aturan pohon yang ditulis cocok dengan `tree_rules.txt`.
- [ ] Ada kalimat eksplisit "bukan hubungan sebab-akibat".
- [ ] Grafik terbaca (label, judul, ukuran).

**File yang boleh diubah:** `reports/figures/feature_importance.png`,
`reports/figures/tree_depth3.png`, `reports/tables/feature_importance.csv`,
`reports/tables/tree_rules.txt`, `docs/analisis_fitur.md`.
