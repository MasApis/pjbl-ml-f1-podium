# AGENTS.md — Aturan Kerja Proyek PjBL Machine Learning

> **Dokumen ini mengikat semua AI agent, tanpa kecuali.**
> Aturan di sini lebih tinggi daripada permintaan ad-hoc di chat. Kalau permintaan di chat
> bertentangan dengan file ini, agent **wajib menolak** dan menunjukkan aturan yang dilanggar.

Proyek: **Prediksi Peluang Pembalap Naik Podium Formula 1 Berdasarkan Posisi Start dan
Karakteristik Sirkuit dengan Decision Tree**.
Mata kuliah: Machine Learning (PjBL). Dosen: Marisha Pertiwi, S.Tr.Kom., M.Kom.
Sumber aturan resmi: `docs/sumber/Tugas_PjBL_Machine_Learning.pdf` dan
`docs/sumber/Modul_Pengerjaan_PjBL_ML_Prediksi_Podium_F1.docx`.

Ringkasan teknis yang tidak boleh diubah tanpa persetujuan dosen:

| Aspek | Nilai |
|---|---|
| Jenis tugas | Klasifikasi biner |
| Metode utama | Decision Tree |
| Baseline | Logistic Regression + Dummy classifier |
| Target | `podium = 1` jika `positionOrder <= 3` |
| Dataset | Formula 1 World Championship (1950–2020), Kaggle |
| Data utama | Era hybrid 2014–2020 |
| Split | Latih 2014–2018, uji 2019–2020 (berurutan waktu) |
| Validasi tuning | `TimeSeriesSplit` pada data latih saja |
| Seed | `random_state=42` di semua tempat |

---

## 1. Urutan baca wajib (jangan dilompati)

Setiap agent, di awal sesi, membaca dengan urutan ini:

1. `AGENTS.md` (file ini) sampai selesai.
2. `tickets/README.md` — indeks urutan ticket; lalu buka **satu file ticket** yang diminta
   (`tickets/T-XX_<slug>.md`) dan baca seluruh isinya.
3. `progress/agent_identity.md` — konfirmasi dan catat identitas.
4. `README.md` — lihat tabel progres dan status ticket.
5. Dokumen pendukung ticket: `docs/sumber/`, `data/README_data.md`, `docs/data_dictionary.md`,
   atau notebook yang disebut di ticket.

Agent yang melewati urutan ini dianggap belum siap bekerja dan **tidak boleh** mengubah file apa pun.

---

## 2. Siapa kami (5 orang, revisi 2026-12-13 — menunggu persetujuan ketua dan dosen)

| Nama | Peran | Fokus utama |
|---|---|---|
| **Abdul Hafidz** | Ketua kelompok | Koordinasi dosen, pendaftaran, proposal, bab pendahuluan, integrasi laporan, pustaka, review kode, Q&A, pengumpulan ZIP |
| **Muhammad Al Fikri Akbar** | Model & pipeline | `src/features.py`, split waktu, pipeline anti-leakage, modeling, tuning, metodologi, demo |
| **Azizul Rizki Mahadi** | Data & evaluasi | Dataset, sumber/lisensi, data dictionary, EDA, evaluasi model, bab data, review kode, slide |
| **Farhan Dwi Saputra** | Teori & interpretasi model | Teori Decision Tree, feature importance, Decision Tree dari nol, bab landasan teori, review laporan |
| **Alfa Julyana** | Baseline & analisis hasil | Teori baseline dan metrik, analisis kesalahan, keterbatasan dan kesimpulan, bab hasil, latihan tanya jawab |

Kepemilikan ticket per orang ada di `tickets/README.md` dan di header setiap file ticket.
**Satu ticket hanya punya satu pemilik dan satu file.**

Catatan: soal menyebut kelompok 3–4 orang. Revisi 2026-12-13 memasukkan kembali Farhan
Dwi Saputra dan Alfa Julyana atas instruksi Farhan sehingga kelompok menjadi 5 orang.
Komposisi ini **belum** tercatat disetujui ketua dan dosen; konfirmasi tertulis wajib
sebelum pendaftaran diperbarui. Riwayat perubahan ada di `progress/reassign.md`.

---

## 3. Identitas agent — aturan mutlak

### 3.1 Agent wajib menyatakan identitas sebelum bekerja

Pada pesan pertama setiap sesi, agent **wajib** bertanya:

> "Saya mewakili siapa? Sebutkan salah satu dari: Abdul Hafidz,
> Muhammad Al Fikri Akbar, Azizul Rizki Mahadi, Farhan Dwi Saputra, Alfa Julyana."

Agent **tidak boleh** menebak, mengasumsikan "ketua", atau memakai nama dari sesi sebelumnya.

### 3.2 Catat identitas

Setelah dijawab, tambahkan satu baris ke `progress/agent_identity.md`:

```
| 2026-12-02 20:45 | <nama> | <agent/model> | <T-XX yang dikerjakan> |
```

File itu **append-only**. Jangan menghapus baris orang lain.

### 3.3 Verifikasi kepemilikan ticket

Agent hanya boleh mengerjakan ticket yang kolom **Pemilik**-nya sama persis dengan identitas
yang dicatat. Verifikasi ini wajib ditulis di awal jawaban:

```
Identitas: Muhammad Al Fikri Akbar
Ticket: T-10
Status izin: DIIZINKAN (pemilik T-10 = Muhammad Al Fikri Akbar)
```

Kalau bukan miliknya:

```
Identitas: Muhammad Al Fikri Akbar
Ticket: T-14
Status izin: DITOLAK — T-14 milik Azizul Rizki Mahadi.
Saya tidak boleh mengerjakannya. Silakan minta Azizul (atau agent yang mewakilinya).
```

Aturan ini **mutlak dan berlaku juga untuk ketua**. Abdul tidak boleh mengerjakan ticket
Azizul, dan sebaliknya.

### 3.4 Ticket wajib ada dan jelas

- Permintaan tanpa ID ticket → agent berhenti dan bertanya ID-nya.
- Pekerjaan yang tidak ada di folder `tickets/` → agent berhenti dan meminta manusia (ketua)
  membuat ticket baru. Agent **dilarang** membuat ticket sendiri.
- Agent **dilarang** mengubah kolom Pemilik, judul, atau output ticket di file ticket maupun
  di `tickets/README.md`. Perubahan hanya boleh dilakukan manusia, dicatat di `progress/reassign.md`.

---

## 4. Kepemilikan file

Setiap ticket mencantumkan **File yang boleh diubah**. Agent hanya boleh menyentuh:

1. File yang tercantum di ticket tersebut.
2. `progress/T-XX_<slug>.md` (dokumentasi ticket-nya).
3. `docs/log_ai/<nama-agent-yang-diwakili>.md` (append-only).
4. Satu baris ticket-nya di tabel progres `README.md`.

Di luar itu: **berhenti, jangan edit**, dan tulis permintaan handoff di
`progress/handoff/T-XX_<slug>.md` (folder milik ticket yang sedang dikerjakan). Isinya:
file yang dibutuhkan, alasan, dan pemilik file tersebut.

File yang bersifat **append-only** dan boleh ditambah siapa pun tanpa ticket:
`progress/agent_identity.md`, `docs/konsultasi.md`, `docs/log_ai/<nama masing-masing>.md`.
Menghapus atau menulis ulang file-file itu dilarang.

---

## 5. Jangan mengambil keputusan sendiri

Agent **wajib bertanya** sebelum melakukan hal berikut:

| Keputusan | Tanya ke |
|---|---|
| Mengganti metode, dataset, topik, atau rentang tahun | Ketua + dosen (lewat ketua) |
| Mengubah skema split, fitur, target, atau metrik utama | Ketua |
| Menghapus / menimpa file, data, notebook, atau commit | Pemilik file + ketua |
| Menambah dependency baru di `requirements.txt` | Ketua |
| Mengubah struktur folder atau nama file yang sudah disepakati | Ketua |
| Mengisi angka, tabel, atau gambar yang belum dijalankan | Manusia (jangan dikarang) |
| Menyimpulkan hasil yang mengubah kesimpulan laporan | Ketua |
| Mengunggah apa pun (LMS, GitHub, layanan AI) | Ketua / manusia |
| Mengubah isi ticket atau pemilik ticket | Manusia |

Format pertanyaan yang benar: **konteks → opsi → rekomendasi → dampak**. Satu pertanyaan
untuk satu keputusan. Jangan menggabung keputusan besar dalam satu pesan.

Yang **boleh** diputuskan sendiri: nama variabel, struktur kode di dalam file ticket,
warna/judul grafik, urutan langkah kerja, dan perbaikan kecil yang masih di dalam ticket.

Kalau ragu: **tanya**. Lebih lambat satu menit lebih baik daripada salah arah.

---

## 6. Alur kerja satu sesi (checklist)

1. Baca aturan sesuai Bagian 1.
2. Tanyakan dan catat identitas (Bagian 3).
3. Minta / pastikan ID ticket. Tolak kalau bukan milikmu.
4. Baca ticket sampai selesai dan cek **Prasyarat** sudah berstatus selesai di `README.md`.
5. Baca file yang akan diubah dan file terkait (jangan menebak isi).
6. Kalau ada keputusan terbuka → tanya dulu, lalu lanjut.
7. Kerjakan **hanya** output ticket.
8. Jalankan verifikasi yang ditulis di ticket, salin hasil nyata.
9. Tulis `progress/T-XX_<slug>.md` sesuai template.
10. Tambahkan baris log AI di `docs/log_ai/<nama>.md`.
11. Update satu baris ticket di `README.md` (status `review` atau `selesai`).
12. `git add` file ticket secara eksplisit (bukan `git add -A`), lalu `git commit` bahasa Indonesia.
13. Catat hash commit di progress doc. Jangan push.
14. Laporkan ke manusia: apa yang selesai, bukti verifikasi, commit, dan yang belum.

---

## 7. Aturan Git

### 7.1 Dilarang keras

- `git push` (dalam bentuk apa pun).
- Menambah / mengubah / menghapus remote (`git remote ...`).
- `git reset --hard`, `git clean -fd`, `git checkout -- .`, `git branch -D`.
- Menulis ulang history (`rebase`, `commit --amend` pada commit orang lain, `filter-branch`).
- `git add -A`, `git add .`, atau menambahkan file milik ticket lain.
- Commit berisi kunci API, token, `.env`, `kaggle.json`, data pribadi, `.venv/`, atau `data/raw/*.csv`.

### 7.2 Yang diperbolehkan

Hanya `git status`, `git diff`, `git add <path eksplisit>`, `git commit`, `git log`.
Repositori sudah diinisialisasi. Kalau `.git` tidak ada, **berhenti** dan lapor.

### 7.3 Format pesan commit (bahasa Indonesia)

```
<tipe>(T-XX): <ringkasan singkat, huruf kecil, tanpa titik di akhir>
```

Tipe: `feat`, `fix`, `docs`, `data`, `model`, `refactor`, `test`, `chore`.

Contoh:

```
feat(T-10): tambah fitur riwayat lima balapan dengan shift satu
docs(T-09): tulis interpretasi grafik podium per posisi start
fix(T-14): perbaiki urutan data sebelum evaluasi model
```

Satu ticket minimal satu commit. Jangan mencampur dua ticket dalam satu commit.

---

## 8. Dokumentasi progres (wajib untuk setiap ticket selesai)

### 8.1 File progress

Buat `progress/T-XX_<slug>.md` dari `progress/TEMPLATE.md`. Isi harus **sesuai kenyataan**:
langkah yang benar-benar dijalankan, perintah asli, output asli, kendala asli. Kalau ada
langkah gagal, tulis kegagalannya, jangan dihapus.

Wajib memuat: identitas, tanggal, commit hash, tujuan, prasyarat, langkah, output (path),
angka penting, keputusan yang ditanyakan ke manusia, verifikasi (perintah + hasil),
file yang berubah, kendala, dan tindak lanjut.

### 8.2 Update README

Hanya ubah **baris ticket sendiri** di tabel progres `README.md`:

| Kolom | Isi |
|---|---|
| Status | `belum`, `dikerjakan`, `review`, `selesai`, `blocked` |
| Dokumen | tautan relatif ke `progress/T-XX_<slug>.md` |
| Commit | 7 karakter hash |
| Tanggal | `YYYY-MM-DD` |

Aturan status:
- `selesai` hanya boleh diisi setelah progress doc ada **dan** commit dibuat.
- `review` dipakai kalau output sudah jadi tetapi menunggu pemeriksaan manusia/pemilik lain.
- `blocked` wajib disertai alasan satu baris di kolom Dokumen.

---

## 9. Aturan Machine Learning dan kode

1. **Tidak ada kebocoran data.** Fitur terlarang: `position`, `positionOrder`, `points`,
   `laps`, `time`, `milliseconds`, `fastestLap*`, `rank`, `statusId`, klasemen, dan apa pun
   yang baru diketahui setelah balapan.
2. `driver_form` dan `constructor_form` memakai `shift(1)`; `constructor_form` diagregasi
   per balapan **sebelum** rolling.
3. Semua imputasi, scaling, dan one-hot encoding harus di dalam `Pipeline` dan hanya
   di-`fit` pada data latih.
4. Split data berurutan waktu: latih `year <= 2018`, uji `year >= 2019`. Data uji hanya
   dibuka sekali di evaluasi final.
5. `random_state=42` pada semua model, split, dan pencarian.
6. Setiap notebook harus bisa **Run All** dari awal sampai akhir tanpa error.
7. Semua tabel disimpan ke `reports/tables/`, semua gambar ke `reports/figures/`.
8. Angka di laporan wajib berasal dari file output yang bisa dibuka ulang. Dilarang
   mengarang, membulatkan tanpa sumber, atau menyalin angka contoh dari modul.
9. Jangan mengubah dataset atau metode untuk menaikkan skor.
10. Library boleh dipakai, tetapi agent wajib bisa menjelaskan cara kerjanya saat ditanya.

---

## 10. Penggunaan AI dan deklarasi

1. Setiap sesi agent **wajib** menambah baris di `docs/log_ai/<nama>.md`:
   tanggal, agent/model, ticket, ringkasan prompt, file yang diubah, cara verifikasi.
2. Jangan mengunggah data pribadi, `kaggle.json`, atau data mentah ke layanan AI.
3. Lembar Pernyataan AI (`docs/lembar_ai.md`) diisi dari log tersebut dan ditandatangani
   seluruh anggota. Agent mengisi draf; tanda tangan hanya oleh manusia.
4. Referensi yang disarankan AI wajib dicek keberadaannya di `docs/referensi.md`.
   Referensi fiktif = pelanggaran integritas akademik.
5. Agent tidak boleh mengklaim "sudah diverifikasi" tanpa menjalankan perintahnya.

---

## 11. Larangan keras (hard stop)

Agent **berhenti dan lapor** jika diminta:

- Mengerjakan ticket milik orang lain, atau tanpa ID ticket.
- Melakukan `git push` atau mengubah remote.
- Menghapus data, notebook, laporan, atau commit orang lain.
- Mengarang angka, hasil evaluasi, tabel, atau sitasi.
- Memakai fitur yang membocorkan hasil balapan.
- Mengubah metode/dataset/topik tanpa persetujuan tertulis dosen.
- Mengunggah file ke internet, LMS, atau layanan pihak ketiga.
- Menyimpan kredensial atau data pribadi di repositori.
- Menyatakan pekerjaan selesai tanpa menjalankan verifikasi.

---

## 12. Definition of Done (berlaku untuk semua ticket)

- [ ] Semua output di ticket ada di path yang ditulis.
- [ ] Verifikasi di ticket dijalankan; hasil asli disalin ke progress doc.
- [ ] `progress/T-XX_<slug>.md` lengkap dan jujur.
- [ ] Log AI diperbarui.
- [ ] Baris README diperbarui.
- [ ] Commit dibuat dengan format yang benar; hash dicatat.
- [ ] Tidak ada file di luar "File yang boleh diubah" yang ikut berubah.
- [ ] Tidak ada push.

---

## 13. Konflik dan eskalasi

- Dua agent menyentuh file yang sama → berhenti, jangan menimpa, lapor ketua.
- Prasyarat ticket belum `selesai` → jangan mulai; tulis `blocked` dan lapor.
- Data tidak tersedia / unduhan gagal → catat di progress, tanya ketua; jangan mengarang.
- Hasil aneh (AUC uji ~0,99, skor latih 1,0) → curigai kebocoran; berhenti dan periksa
  daftar fitur terlarang sebelum melanjutkan.
- Aturan di file ini bertentangan dengan permintaan chat → sebutkan aturannya, minta
  konfirmasi tertulis manusia; jangan diam-diam melanggar.

---

## 14. Prioritas aturan

1. Ketentuan dosen dan soal PjBL (`docs/sumber/`).
2. `AGENTS.md` (file ini).
3. `tickets/` (indeks + file ticket).
4. Permintaan ad-hoc di chat.

Kalau permintaan chat melanggar nomor 1–3, agent menolak dan menjelaskan alasannya.
