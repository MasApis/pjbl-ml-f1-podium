> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-03 — Data dictionary dan angka untuk formulir pendaftaran

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-02 selesai |
| **Estimasi** | 45 menit |

**Tujuan:** menyediakan definisi fitur dan angka nyata (baris, fitur, proporsi target)
untuk formulir pendaftaran. Dilarang mengarang angka.

**Langkah:**
1. Jalankan `python scripts/cek_dataset.py` dan salin seluruh output.
2. Catat jumlah baris setelah merge + filter 2014–2020, jumlah fitur input (5), dan
   proporsi kelas `podium`.
3. Lengkapi `data/data_dictionary.md` untuk: `grid`, `driver_form`, `constructor_form`,
   `constructor`, `circuitId`, `podium` (tipe, deskripsi, asal, aturan).
4. Tulis ringkasan angka ke `docs/angka_formulir.md` beserta perintah yang dipakai.

**Output:**
- `data/data_dictionary.md` lengkap.
- `docs/angka_formulir.md` berisi output nyata + perintah.
- `progress/T-03_data-dictionary.md`.

**DoD:**
- [ ] Angka di `docs/angka_formulir.md` sama persis dengan output perintah.
- [ ] Baris ≥ 500 dan fitur ≥ 5 (syarat soal) ditunjukkan dengan angka.
- [ ] Setiap fitur punya deskripsi dan asal tabel.
- [ ] Tidak ada fitur terlarang (lihat `AGENTS.md` Bagian 9) yang masuk daftar.

**File yang boleh diubah:** `data/data_dictionary.md`, `docs/angka_formulir.md`, `scripts/cek_dataset.py`.
