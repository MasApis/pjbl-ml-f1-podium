> Kembali ke [indeks ticket](README.md).
> Pemilik: **Azizul Rizki Mahadi**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-07 — Draf teori baseline dan metrik evaluasi

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-04 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menjelaskan Logistic Regression, Dummy, dan metrik evaluasi dengan benar.

**Langkah:**
1. Tulis `docs/proposal/03_teori_baseline_metrik.md`: Logistic Regression (sigmoid, log-odds,
   kebutuhan scaling, koefisien), Dummy (batas bawah), dan alasan memakai baseline.
2. Jelaskan metrik: accuracy, precision, recall, F1, ROC-AUC, kurva PR, confusion matrix,
   dan mengapa akurasi menyesatkan pada kelas tidak seimbang.
3. Jelaskan hubungan ambang 0,5 dengan precision/recall.
4. Tambahkan 2 referensi terverifikasi ke `docs/referensi.md`.

**Output:**
- `docs/proposal/03_teori_baseline_metrik.md`.
- `docs/referensi.md` bertambah 2 baris.
- `progress/T-07_teori-baseline-metrik.md`.

**DoD:**
- [ ] Definisi tiap metrik benar dan diberi contoh interpretasi podium.
- [ ] Dijelaskan kapan precision lebih penting daripada recall (dan sebaliknya).
- [ ] Ditulis dengan bahasa sendiri.
- [ ] Referensi sudah dibuka dan dicatat.

**File yang boleh diubah:** `docs/proposal/03_teori_baseline_metrik.md`, `docs/referensi.md` (append).
