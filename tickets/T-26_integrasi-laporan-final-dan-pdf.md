> Kembali ke [indeks ticket](README.md).
> Pemilik: **Abdul Hafidz**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-26 — Integrasi laporan final dan PDF

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-20, T-21, T-22, T-23, T-24, T-25 selesai |
| **Estimasi** | 2–3 jam |

**Tujuan:** menghasilkan laporan final 12–20 halaman sesuai sistematika soal.

**Langkah:**
1. Buat `docs/laporan/00_cover.md` dan `docs/laporan/07_lampiran.md` (pernyataan AI,
   lembar kontribusi, potongan kode penting).
2. Gabungkan seluruh bab menjadi `reports/laporan/laporan_final.md`; beri nomor halaman,
   daftar isi, nomor tabel/gambar.
3. Ekspor ke PDF `reports/laporan/PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.pdf`
   memakai alat yang tersedia (LibreOffice/pandoc). Kalau tidak ada, hasilkan `.md` final
   dan **tanya ketua** untuk ekspor manual.
4. Hitung halaman isi (tanpa lampiran) dan catat; target 12–20.

**Output:**
- `reports/laporan/laporan_final.md`.
- `reports/laporan/PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.pdf`.
- `progress/T-26_laporan-final.md`.

**DoD:**
- [ ] PDF terbuka dan halaman isi 12–20.
- [ ] Sistematika sesuai Bab 14.1 modul.
- [ ] Semua tabel/gambar bernomor dan dirujuk.
- [ ] Identitas kelompok lengkap.
- [ ] Tidak ada placeholder `[NIM]` yang tertinggal (atau dicatat alasannya).

**File yang boleh diubah:** `docs/laporan/00_cover.md`, `docs/laporan/07_lampiran.md`,
`reports/laporan/`.
