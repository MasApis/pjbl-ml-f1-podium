# T-32 — Penyesuaian komposisi kelompok menjadi tiga orang

| | |
|---|---|
| Pemilik | Abdul Hafidz |
| Agent/model | OpenCode — DeepSeek V4.1 Flash Free |
| Tanggal mulai | 2026-12-02 |
| Tanggal selesai | 2026-12-02 |
| Commit | `87d2a9e` |
| Status | `selesai` |

## Tujuan

Menyelaraskan seluruh dokumen repo setelah komposisi kelompok berubah menjadi 3 orang
(Abdul Hafidz, Muhammad Al Fikri Akbar, Farhan Dwi Saputra), tanpa mengubah ticket yang
sudah `selesai` (T-00, T-01).

## Prasyarat dan input

- Ticket prasyarat: T-01 `selesai` (README).
- File yang dibaca: `AGENTS.md`, `tickets/README.md`, `README.md`, `progress/agent_identity.md`,
  `docs/pendaftaran.md`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md`, `docs/konsultasi.md`,
  `docs/sumber/Tugas_PjBL_Machine_Learning.pdf` (§3 Ketentuan Kelompok),
  `docs/sumber/Modul_Pengerjaan_PjBL_ML_Prediksi_Podium_F1.docx` (§2.1 Pembagian tugas).

## Langkah yang benar-benar dijalankan

1. Catat identitas sesi: Abdul Hafidz (`progress/agent_identity.md`).
2. Tulis keputusan + pengalihan pemilik di `progress/reassign.md`.
3. Ganti kolom Pemilik di 11 file ticket (header + tabel) dengan `perl -pi -e`.
4. Ganti kolom Pemilik 11 baris di `tickets/README.md` dan 11 baris di tabel progres
   `README.md` dengan regex berjangkar ID ticket.
5. Perbarui `AGENTS.md` Bagian 2 (3 orang), daftar identitas Bagian 3.1, dan contoh
   Bagian 3.3.
6. Perbarui baris Anggota `README.md`, `docs/pendaftaran.md`, `docs/lembar_ai.md`,
   `docs/lembar_kontribusi.md`.
7. Tambah baris baru di `docs/konsultasi.md` dan `docs/log_ai/abdul_hafidz.md` (append).
8. Tambah ticket T-32 di `tickets/README.md` dan tabel progres `README.md`.

## Output

| Path | Isi | Status |
|---|---|---|
| `progress/reassign.md` | keputusan + tabel 11 ticket yang pindah pemilik | dibuat |
| `tickets/T-32_penyesuaian-komposisi-kelompok.md` | ticket pekerjaan ini | dibuat |
| `tickets/README.md` | 11 kolom Pemilik + baris T-32 | diperbarui |
| `README.md` | baris Anggota + 11 baris Pemilik + baris T-32 | diperbarui |
| `AGENTS.md` | Bagian 2, 3.1, 3.3 | diperbarui |
| `docs/pendaftaran.md`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md` | daftar anggota | diperbarui |
| `docs/konsultasi.md`, `docs/log_ai/abdul_hafidz.md` | satu baris baru | diperbarui |
| `progress/agent_identity.md` | satu baris identitas | diperbarui |
| 11 file `tickets/T-XX_*.md` | header + tabel Pemilik | diperbarui |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Ticket pindah pemilik | 11 | `progress/reassign.md` |
| Ticket per pemilik setelah perubahan | Abdul 16, Fikri 8, Farhan 8 (termasuk T-32) | hitungan `tickets/README.md` |
| Ticket `selesai` yang berubah | 0 | `git diff --name-only` |
| File berubah (tanpa docx sumber) | 21 | `git diff --stat` |

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| Roster final 3 orang? | Abdul Hafidz, Muhammad Al Fikri Akbar, Farhan Dwi Saputra (Alfa dan Azizul keluar) | 2026-12-02 |
| Perlu persetujuan dosen untuk perubahan anggota? | Ketua: tidak perlu, keputusan murni ketua dan menjadi tanggung jawabnya | 2026-12-02 |
| Boleh agent mengubah kolom Pemilik? | Boleh, atas instruksi ketua; dicatat di `progress/reassign.md` | 2026-12-02 |

## Verifikasi

```bash
grep -rn "Alfa Julyana\|Azizul Rizki Mahadi" --include=*.md . | grep -v "^./.venv" | cut -d: -f1 | sort | uniq -c
grep -o "| Abdul Hafidz \|| Muhammad Al Fikri Akbar \|| Farhan Dwi Saputra " tickets/README.md | sort | uniq -c
git diff --name-only | grep -E "T-00|T-01"
git diff --stat | tail -1
```

Hasil:

```text
      1 ./AGENTS.md
      1 ./docs/konsultasi.md
      1 ./docs/log_ai/abdul_hafidz.md
      1 ./docs/log_ai/alfa_julyana.md
      1 ./docs/log_ai/azizul_rizki_mahadi.md
     12 ./progress/reassign.md
      2 ./progress/T-00_starter.md
      1 ./progress/T-01_verifikasi-lingkungan.md
      1 ./tickets/T-32_penyesuaian-komposisi-kelompok.md
     16 | Abdul Hafidz
      8 | Farhan Dwi Saputra
      8 | Muhammad Al Fikri Akbar
T-00/T-01 tidak berubah
 21 files changed, 72 insertions(+), 74 deletions(-)
```

Sisa kemunculan nama hanya di catatan sejarah (`progress/T-00`, `progress/T-01`,
`docs/konsultasi.md`, `docs/log_ai/`), di `progress/reassign.md`, di catatan `AGENTS.md`,
dan di ticket T-32 ini. Tidak ada lagi di kolom Pemilik.

## Kendala dan solusi

- Soal PjBL §3 menyebut pergantian anggota butuh persetujuan dosen. Ketua memutuskan
  tidak perlu. Keputusan dicatat apa adanya di `progress/reassign.md`; tidak ada klaim
  "disetujui dosen" di dokumen mana pun.
- `docs/sumber/Modul_Pengerjaan_PjBL_ML_Prediksi_Podium_F1.docx` sudah berstatus `M` di
  `git status` sebelum sesi ini; file itu **tidak** ikut di-commit.

## File yang berubah

Lihat tabel Output. Tidak ada file di luar daftar ticket T-32 yang diubah.

## Tindak lanjut

- [ ] Konfirmasi tertulis ke dosen soal komposisi 3 orang (keputusan ketua, belum ada
      persetujuan dosen). Bila dosen menolak, balik perubahan ini.
- [ ] Perbarui NIM di `docs/lembar_ai.md`, `docs/lembar_kontribusi.md`, `docs/pendaftaran.md`
      (manusia).
