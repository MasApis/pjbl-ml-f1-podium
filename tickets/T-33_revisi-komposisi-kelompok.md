> Kembali ke [indeks ticket](README.md).
> Pemilik: **Abdul Hafidz**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-33 — Revisi komposisi kelompok dan pemerataan porsi tugas

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-32 selesai |
| **Estimasi** | 60 menit |

**Tujuan:** mengoreksi roster hasil T-32. Kelompok final: **Abdul Hafidz (ketua),
Muhammad Al Fikri Akbar, Azizul Rizki Mahadi**. Farhan Dwi Saputra keluar; Azizul masuk
kembali. Porsi ticket diratakan 10 / 10 / 10 (tidak termasuk T-01 yang sudah `selesai`,
T-32/T-33 yang administratif, dan T-00 milik scaffolder).

**Langkah:**
1. Catat roster baru dan pengalihan pemilik di `progress/reassign.md` (bagian baru, append).
2. Pindahkan kolom **Pemilik** 17 ticket di `tickets/README.md` dan di header + tabel tiap
   file ticket.
3. Perbarui baris **Anggota** `README.md`, `docs/pendaftaran.md`, `docs/lembar_ai.md`,
   `docs/lembar_kontribusi.md`.
4. Perbarui `AGENTS.md` Bagian 2, daftar identitas Bagian 3.1, dan contoh Bagian 3.3.
5. Tambah satu baris di `docs/konsultasi.md` dan `docs/log_ai/abdul_hafidz.md` (append).
6. Jangan menyentuh `progress/T-00`, `progress/T-01`, `progress/T-32`, `tickets/T-32`,
   dan `docs/log_ai/` anggota yang keluar — itu catatan sejarah.

**Output:**
- `progress/reassign.md` bagian "2026-12-02 (revisi)".
- `progress/T-33_revisi-komposisi-kelompok.md`.
- Dokumen komposisi kelompok konsisten di seluruh repo.

**DoD:**
- [ ] `grep -rn "Farhan Dwi Saputra"` hanya menyisakan catatan sejarah dan
      `progress/reassign.md`.
- [ ] Jumlah ticket per orang 10 / 10 / 10 (tanpa T-01, T-32, T-33, T-00).
- [ ] `tickets/README.md` dan tabel progres `README.md` cocok.
- [ ] Commit bahasa Indonesia, tanpa push.

**File yang boleh diubah:** `README.md`, `AGENTS.md`, `tickets/README.md`,
`tickets/T-02_*.md`, `tickets/T-03_*.md`, `tickets/T-06_*.md`, `tickets/T-07_*.md`,
`tickets/T-09_*.md`, `tickets/T-12_*.md`, `tickets/T-13_*.md`, `tickets/T-14_*.md`,
`tickets/T-15_*.md`, `tickets/T-16_*.md`, `tickets/T-17_*.md`, `tickets/T-18_*.md`,
`tickets/T-21_*.md`, `tickets/T-22_*.md`, `tickets/T-24_*.md`, `tickets/T-27_*.md`,
`tickets/T-29_*.md`, `docs/pendaftaran.md`, `docs/lembar_ai.md`,
`docs/lembar_kontribusi.md`, `docs/konsultasi.md` (append),
`docs/log_ai/abdul_hafidz.md` (append), `progress/reassign.md`,
`progress/agent_identity.md` (append), `progress/T-33_revisi-komposisi-kelompok.md`.
