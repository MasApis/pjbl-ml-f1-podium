> Kembali ke [indeks ticket](README.md).
> Pemilik: **Abdul Hafidz**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-31 — Paket ZIP final dan pengumpulan LMS

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-26, T-27, T-28, T-29, T-30 selesai; lembar AI & kontribusi ditandatangani |
| **Estimasi** | 2 jam |

**Tujuan:** mengumpulkan paket sesuai ketentuan Bagian 12 soal.

**Langkah:**
1. Isi final `docs/lembar_ai.md` dari log AI semua anggota; cetak, tanda tangani manusia,
   pindai ke `reports/laporan/lampiran_ai.pdf`.
2. Isi `docs/lembar_kontribusi.md` (persentase + penilaian sejawat); tanda tangan; pindai.
3. Susun paket di `dist/`:
   `PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.zip` berisi laporan PDF, notebook/kode,
   dataset (atau `data/README_data.md` + tautan bila lisensi tidak mengizinkan), README,
   requirements, lembar AI, lembar kontribusi.
4. Uji zip: ekstrak ke folder sementara, jalankan sesuai README.
5. Unggah ke LMS oleh ketua; simpan bukti `docs/bukti/pengumpulan_YYYYMMDD.png`.
6. Perbarui README (bagian status akhir) dan progress doc.

**Output:**
- `dist/PJBL_ML_[Kelas]_Kelompok[No]_DecisionTree.zip`.
- `reports/laporan/lampiran_ai.pdf`, `reports/laporan/lampiran_kontribusi.pdf`.
- `docs/bukti/pengumpulan_YYYYMMDD.png`.
- `progress/T-31_pengumpulan.md`.

**DoD:**
- [ ] Nama ZIP sesuai format soal.
- [ ] Ekstrak + jalankan ulang berhasil (output disalin).
- [ ] Tidak ada `.venv/`, `.git/`, kredensial, atau data pribadi di ZIP.
- [ ] Lembar AI dan kontribusi ada dan ditandatangani.
- [ ] Bukti unggah LMS tersimpan.
- [ ] Tidak ada `git push` yang dilakukan agent.

**File yang boleh diubah:** `dist/`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md`,
`reports/laporan/lampiran_*`, `docs/bukti/`, `README.md` (bagian status akhir).
