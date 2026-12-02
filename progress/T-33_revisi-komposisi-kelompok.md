# T-33 — Revisi komposisi kelompok dan pemerataan porsi tugas

| | |
|---|---|
| Pemilik | Abdul Hafidz |
| Agent/model | OpenCode — DeepSeek V4.1 Flash Free |
| Tanggal mulai | 2026-12-02 |
| Tanggal selesai | 2026-12-02 |
| Commit | `9b081fe` |
| Status | `selesai` |

## Tujuan

Mengoreksi roster hasil T-32. Kelompok final: Abdul Hafidz (ketua), Muhammad Al Fikri
Akbar, Azizul Rizki Mahadi. Farhan Dwi Saputra keluar, Azizul masuk kembali. Porsi ticket
diratakan sehingga tidak condong ke ketua.

## Prasyarat dan input

- Ticket prasyarat: T-32 `selesai` (README).
- File yang dibaca: `AGENTS.md`, `tickets/README.md`, `README.md`,
  `progress/reassign.md`, `docs/pendaftaran.md`, `docs/lembar_ai.md`,
  `docs/lembar_kontribusi.md`, `docs/konsultasi.md`,
  `docs/sumber/Modul_Pengerjaan_PjBL_ML_Prediksi_Podium_F1.docx` (§2.1 pembagian tugas).

## Langkah yang benar-benar dijalankan

1. Catat roster final + tabel pengalihan 17 ticket di `progress/reassign.md` (bagian
   "revisi", append).
2. Ganti kolom Pemilik di 17 file ticket (header + tabel) dengan `perl -pi -e`:
   T-02/T-03/T-09/T-22 Fikri→Azizul; T-06/T-12/T-13/T-15/T-18/T-21 Farhan→Fikri;
   T-07 Farhan→Azizul; T-14/T-16/T-17/T-24/T-29 Abdul→Azizul; T-27 Azizul→Abdul.
3. Ganti kolom Pemilik 17 baris di `tickets/README.md` dan `README.md` (regex berjangkar
   ID).
4. Perbarui `AGENTS.md` Bagian 2, 3.1, 3.3; baris Anggota `README.md`;
   `docs/pendaftaran.md`; `docs/lembar_ai.md`; `docs/lembar_kontribusi.md`.
5. Tambah ticket T-33 di `tickets/README.md` + tabel progres; append
   `docs/konsultasi.md` dan `docs/log_ai/abdul_hafidz.md`.

## Output

| Path | Isi | Status |
|---|---|---|
| `progress/reassign.md` | bagian "revisi": roster final + tabel 17 ticket | diperbarui |
| `tickets/T-33_revisi-komposisi-kelompok.md` | ticket pekerjaan ini | dibuat |
| `tickets/README.md` | 17 kolom Pemilik + baris T-33 | diperbarui |
| `README.md` | baris Anggota + 17 baris Pemilik + baris T-33 | diperbarui |
| `AGENTS.md` | Bagian 2, 3.1, 3.3 | diperbarui |
| `docs/pendaftaran.md`, `docs/lembar_ai.md`, `docs/lembar_kontribusi.md` | daftar anggota | diperbarui |
| `docs/konsultasi.md`, `docs/log_ai/abdul_hafidz.md` | satu baris baru | diperbarui |
| 17 file `tickets/T-XX_*.md` | header + tabel Pemilik | diperbarui |

## Angka/hasil penting

| Metrik | Nilai | Sumber |
|---|---|---|
| Ticket pindah pemilik | 17 | `progress/reassign.md` |
| Porsi final per orang | Abdul 10, Fikri 10, Azizul 10 (tanpa T-00/T-01/T-32/T-33) | hitungan `tickets/README.md` |
| Ticket `selesai` yang berubah | 0 | `git diff --name-only` |

Pembagian per pemilik:

| Pemilik | Ticket |
|---|---|
| Abdul Hafidz | T-04, T-05, T-08, T-20, T-25, T-26, T-27, T-28, T-30, T-31 |
| Muhammad Al Fikri Akbar | T-06, T-10, T-11, T-12, T-13, T-15, T-18, T-19, T-21, T-23 |
| Azizul Rizki Mahadi | T-02, T-03, T-07, T-09, T-14, T-16, T-17, T-22, T-24, T-29 |

## Keputusan yang ditanyakan ke manusia

| Pertanyaan | Jawaban | Tanggal |
|---|---|---|
| Roster final? | Abdul Hafidz (ketua), Muhammad Al Fikri Akbar, Azizul Rizki Mahadi; Farhan keluar | 2026-12-02 |
| Porsi tugas? | Rata 10/10/10, tidak condong ke ketua | 2026-12-02 |
| Persetujuan dosen? | Keputusan murni ketua; belum diminta ke dosen | 2026-12-02 |

## Verifikasi

```bash
grep -rn "Farhan Dwi Saputra" --include=*.md . | grep -v "^./.venv" | cut -d: -f1 | sort | uniq -c
grep -E "^\| T-(0[2-9]|1[0-9]|2[0-9]|3[01]) \|" tickets/README.md | awk -F'|' '{print $4}' | sort | uniq -c
diff <(pemilik tickets/README) <(pemilik README)
git status --short
```

Hasil:

```text
      1 ./AGENTS.md                       (catatan riwayat)
      2 ./docs/konsultasi.md              (riwayat + catatan revisi)
      1 ./docs/log_ai/abdul_hafidz.md     (catatan T-33)
      1 ./docs/log_ai/farhan_dwi_saputra.md (append-only, riwayat)
     14 ./progress/reassign.md            (ledger pengalihan)
      1 ./progress/T-00_starter.md        (riwayat)
      1 ./progress/T-01_verifikasi-lingkungan.md (riwayat)
      4 ./progress/T-32_*.md              (riwayat T-32)
      1 ./tickets/T-32_*.md               (riwayat T-32)
      2 ./tickets/T-33_*.md               (catatan revisi)
     10 Abdul Hafidz / 10 Azizul / 10 Fikri
    daftar ID dan pemilik kedua tabel sama
```

## Kendala dan solusi

- Revisi membuat T-32 (yang sudah `selesai`) berisi roster yang kini usang. Tidak diedit —
  koreksinya dicatat di `progress/reassign.md` bagian "revisi" yang menggantikan keputusan
  T-32.
- `docs/sumber/Modul_...docx` tetap `M` dari luar sesi ini; tidak di-commit.

## File yang berubah

Lihat tabel Output. Tidak ada file di luar daftar ticket T-33.

## Tindak lanjut

- [ ] Konfirmasi ke dosen soal komposisi final 3 orang (persetujuan belum diminta).
- [ ] Isi NIM di lembar AI, lembar kontribusi, dan pendaftaran (manusia).
- [ ] Log AI Farhan (`docs/log_ai/farhan_dwi_saputra.md`) dibiarkan; jangan dihapus.
