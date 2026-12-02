> Kembali ke [indeks ticket](README.md).
> Pemilik: **Azizul Rizki Mahadi**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-16 — Analisis kesalahan pada data uji

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-14 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** menemukan pola kesalahan, bukan sekadar menghitung jumlah.

**Langkah:**
1. Pisahkan false negative (podium terlewat) dan false positive (bukan podium ditebak podium).
2. Simpan `reports/tables/error_fn.csv` dan `reports/tables/error_fp.csv` (kolom penting:
   tahun, round, constructor, grid, probabilitas, target, prediksi).
3. Analisis distribusi: per tim, per rentang `grid`, per sirkuit, per tahun.
4. Tulis `docs/analisis_kesalahan.md`: jumlah FN/FP, pola yang ditemukan, dan penyebab
   yang masuk akal (insiden, safety car, strategi, hujan — fitur yang tidak tersedia).
5. Jangan mengubah model setelah melihat kesalahan; kalau ingin mengubah, ajukan dulu ke ketua.

**Output:**
- `reports/tables/error_fn.csv`, `reports/tables/error_fp.csv`.
- `docs/analisis_kesalahan.md`.
- `progress/T-16_analisis-kesalahan.md`.

**DoD:**
- [ ] FN dan FP dihitung dari data uji, bukan data latih.
- [ ] Ada minimal 3 pola kesalahan dengan angka pendukung.
- [ ] Dijelaskan keterbatasan fitur yang menyebabkan pola tersebut.
- [ ] Tidak ada pemilihan ulang model berdasarkan temuan ini.

**File yang boleh diubah:** `reports/tables/error_*.csv`, `docs/analisis_kesalahan.md`.
