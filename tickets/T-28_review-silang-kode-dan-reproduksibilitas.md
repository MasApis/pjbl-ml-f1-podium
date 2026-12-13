> Kembali ke [indeks ticket](README.md).
> Pemilik: **Azizul Rizki Mahadi**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-28 — Review silang kode dan reproduksibilitas

| | |
|---|---|
| **Pemilik** | Azizul Rizki Mahadi |
| **Prasyarat** | T-19 (jika dikerjakan), T-14 selesai |
| **Estimasi** | 2 jam |

**Tujuan:** membuktikan kode berjalan dari nol dan tidak bocor.

**Langkah:**
1. Di lingkungan bersih: `pip install -r requirements.txt`, lalu jalankan ketiga notebook
   **Run All** dan `python src/features.py`.
2. Periksa daftar fitur terhadap `AGENTS.md` Bagian 9 (tidak ada fitur terlarang).
3. Periksa `random_state=42`, urutan data, pipeline, dan output yang dihasilkan.
4. Cek tidak ada kredensial/data pribadi di repo (`git grep -i "password\|token\|kaggle.json"`).
5. Tulis `docs/review/kode_review.md` dengan bukti perintah + hasil, temuan, dan status.

**Output:** `docs/review/kode_review.md`, `progress/T-28_review-kode.md`.

**DoD:**
- [ ] Run All berhasil dari awal sampai akhir (output disalin).
- [ ] Tidak ada fitur terlarang.
- [ ] Hasil dua kali run sama.
- [ ] Temuan kritis diperbaiki oleh pemilik file (bukan reviewer).

**File yang boleh diubah:** `docs/review/kode_review.md`, `progress/handoff/`.
