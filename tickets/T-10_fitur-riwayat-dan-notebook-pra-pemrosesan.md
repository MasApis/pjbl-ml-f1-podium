> Kembali ke [indeks ticket](README.md).
> Pemilik: **Muhammad Al Fikri Akbar**. Aturan kepemilikan: `AGENTS.md` Bagian 3.

# T-10 — Fitur riwayat dan notebook pra-pemrosesan

| | |
|---|---|
| **Pemilik** | Muhammad Al Fikri Akbar |
| **Prasyarat** | T-09 selesai |
| **Estimasi** | 4–5 jam |

**Tujuan:** membangun tabel model dan fitur tanpa kebocoran data.

**Langkah:**
1. Buat `src/features.py` dengan fungsi: `load_raw()`, `build_base_table()`,
   `add_form_features()`, `filter_era()`, `build_dataset()`.
2. Ikuti urutan Bab 7.3 modul: hitung riwayat dari data penuh terurut waktu **sebelum**
   filter 2014–2020; `grid=0 → 21`; `driver_form` dengan `shift(1).rolling(5, min_periods=1)`;
   `constructor_form` diagregasi per `(constructorId, raceId)` dulu, baru rolling.
3. Buat `notebooks/02_preprocessing.ipynb` yang memanggil fungsi tersebut, menampilkan
   `df.shape`, proporsi target, dan tabel keputusan.
4. Tulis `docs/keputusan_preprocessing.md` (masalah → keputusan → alasan) untuk minimal 8
   keputusan di Bab 7.1.
5. Update `data/data_dictionary.md` bila ada detail baru.
6. Tambahkan self-check di `if __name__ == "__main__":`: cetak shape, jumlah nilai kosong,
   dan assert tidak ada kolom terlarang.

**Output:**
- `src/features.py`.
- `notebooks/02_preprocessing.ipynb` (bagian fitur).
- `docs/keputusan_preprocessing.md`.
- `progress/T-10_fitur-preprocessing.md`.

**DoD:**
- [ ] `python src/features.py` selesai tanpa error dan mencetak shape.
- [ ] Assert kolom terlarang lulus (`position`, `positionOrder`, `points`, dll. tidak masuk fitur).
- [ ] `constructor_form` tidak melihat hasil rekan setim di balapan yang sama.
- [ ] Data tetap terurut `year, round` setelah merge.
- [ ] Setiap keputusan punya alasan, bukan "karena modul".

**File yang boleh diubah:** `src/features.py`, `notebooks/02_preprocessing.ipynb`,
`docs/keputusan_preprocessing.md`, `data/data_dictionary.md`.
