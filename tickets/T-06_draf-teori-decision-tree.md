> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-06 — Draf teori Decision Tree

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-04 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menjelaskan Decision Tree dengan bahasa sendiri, cukup untuk menjawab tanya jawab.

**Langkah:**
1. Tulis `docs/proposal/02_teori_decision_tree.md`: cara kerja, analogi 20 pertanyaan,
   Gini, entropy, information gain, pemilihan split, kriteria berhenti, hiperparameter
   (`max_depth`, `min_samples_leaf`, `criterion`, `ccp_alpha`, `class_weight`).
2. Jelaskan asumsi, kelebihan, keterbatasan (overfitting, tidak stabil, batas tegak lurus,
   bias fitur banyak nilai).
3. Tambahkan 2 referensi terverifikasi ke `docs/referensi.md` (buku CART / ESL / dokumentasi
   scikit-learn). Buka sumbernya; jangan mengarang detail bibliografi.

**Output:**
- `docs/proposal/02_teori_decision_tree.md`.
- `docs/referensi.md` bertambah 2 baris terverifikasi.
- `progress/T-06_teori-decision-tree.md`.

**DoD:**
- [ ] Rumus Gini dan entropy benar dan dijelaskan artinya.
- [ ] Ditulis dengan kalimat sendiri; tidak ada paragraf salin-tempel.
- [ ] Setiap hiperparameter dijelaskan efeknya.
- [ ] Dua referensi sudah dibuka dan dicatat tanggal aksesnya.

**File yang boleh diubah:** `docs/proposal/02_teori_decision_tree.md`, `docs/referensi.md` (append).
