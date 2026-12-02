> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-23 — Bab Metodologi

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-11 selesai |
| **Estimasi** | 90 menit |

**Tujuan:** menulis metodologi yang bisa direproduksi orang lain.

**Langkah:**
1. Buat `docs/laporan/04_metodologi.md`: pra-pemrosesan + alasan, fitur, split waktu,
   pipeline anti-leakage, tiga model, ruang tuning, metrik, dan `random_state`.
2. Sebut nama file/fungsi nyata (`src/features.py`, `src/split.py`) agar bisa dilacak.
3. Tambahkan tabel keputusan pra-pemrosesan ringkas.

**Output:** `docs/laporan/04_metodologi.md`, `progress/T-23_bab-metodologi.md`.

**DoD:**
- [ ] Langkah bisa diikuti dari nol tanpa menebak.
- [ ] Penjelasan anti-leakage eksplisit.
- [ ] Nama file/fungsi cocok dengan kode.
- [ ] Tidak ada hasil evaluasi di bab ini (hasil ada di T-24).

**File yang boleh diubah:** `docs/laporan/04_metodologi.md`.
