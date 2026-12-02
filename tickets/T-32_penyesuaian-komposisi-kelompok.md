> Kembali ke [indeks ticket](README.md).
> Pemilik: **Abdul Hafidz**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-32 — Penyesuaian komposisi kelompok menjadi tiga orang

| | |
|---|---|
| **Pemilik** | Abdul Hafidz |
| **Prasyarat** | T-01 selesai |
| **Estimasi** | 60 menit |

**Tujuan:** menyesuaikan seluruh dokumen setelah komposisi kelompok berubah dari 5 orang
menjadi 3 orang (Abdul Hafidz, Muhammad Al Fikri Akbar, Farhan Dwi Saputra), tanpa mengubah
ticket yang sudah `selesai`.

**Langkah:**
1. Catat keputusan dan pengalihan pemilik ticket di `progress/reassign.md`.
2. Pindahkan kolom **Pemilik** 11 ticket di `tickets/README.md` dan di header + tabel tiap
   file ticket: T-02, T-03, T-09, T-22 (Azizul → Fikri); T-27 (Azizul → Farhan);
   T-07 (Alfa → Farhan); T-14, T-16, T-17, T-24, T-29 (Alfa → Abdul).
3. Perbarui baris **Anggota** di `README.md` dan baris **Pemilik** 11 ticket di tabel progres.
4. Perbarui `AGENTS.md` Bagian 2 dan daftar identitas di Bagian 3.1.
5. Perbarui `docs/pendaftaran.md`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md`.
6. Tambahkan satu baris di `docs/konsultasi.md` dan `docs/log_ai/abdul_hafidz.md` (append).
7. Jangan menyentuh `progress/T-00`, `progress/T-01`, `tickets/T-01`, dan `docs/log_ai/`
   milik anggota yang keluar — itu catatan sejarah dan append-only.

**Output:**
- `progress/reassign.md`.
- `progress/T-32_penyesuaian-komposisi-kelompok.md`.
- Dokumen komposisi kelompok yang konsisten di seluruh repo.

**DoD:**
- [ ] `grep -rn "Alfa Julyana\|Azizul Rizki Mahadi"` hanya menyisakan catatan sejarah
      (`progress/T-00`, `progress/T-01`, `docs/konsultasi.md`, `docs/log_ai/`) dan
      `progress/reassign.md`.
- [ ] Tidak ada ticket `selesai` yang berubah pemiliknya.
- [ ] Tabel progres `README.md` dan `tickets/README.md` cocok satu sama lain.
- [ ] Commit bahasa Indonesia, tanpa push.

**File yang boleh diubah:** `README.md`, `AGENTS.md`, `tickets/README.md`,
`tickets/T-02_*.md`, `tickets/T-03_*.md`, `tickets/T-07_*.md`, `tickets/T-09_*.md`,
`tickets/T-14_*.md`, `tickets/T-16_*.md`, `tickets/T-17_*.md`, `tickets/T-22_*.md`,
`tickets/T-24_*.md`, `tickets/T-27_*.md`, `tickets/T-29_*.md`,
`docs/pendaftaran.md`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md`,
`docs/konsultasi.md` (append), `docs/log_ai/abdul_hafidz.md` (append),
`progress/reassign.md`, `progress/agent_identity.md` (append),
`progress/T-32_penyesuaian-komposisi-kelompok.md`.
