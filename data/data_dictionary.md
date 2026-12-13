# Data Dictionary

> Dilengkapi pada T-03 (definisi) dan T-10 (detail turunan). Satuan data: satu baris =
> satu pembalap pada satu balapan.

| Fitur | Tipe | Deskripsi | Asal | Aturan |
|---|---|---|---|---|
| `grid` | numerik | Posisi start balapan (1 = pole) | `results.grid` | Nilai 0 (pit lane) diganti 21 |
| `driver_form` | numerik | Rata-rata indikator podium pembalap pada 5 balapan sebelumnya | turunan `results` | `shift(1).rolling(5, min_periods=1)` |
| `constructor_form` | numerik | Rata-rata indikator podium tim pada 5 balapan sebelumnya | turunan `results` | agregasi per `raceId` dulu, baru rolling |
| `constructor` | kategorik | Nama tim | `constructors.name` | one-hot, `handle_unknown="ignore"` |
| `circuitId` | kategorik | ID sirkuit | `races.circuitId` | one-hot, `handle_unknown="ignore"` |
| `podium` | target (0/1) | 1 jika finis posisi 1–3 | turunan `results.positionOrder` | `positionOrder <= 3` |

## Kolom yang tidak dipakai (kebocoran data)

`position`, `positionOrder`, `points`, `laps`, `time`, `milliseconds`, `fastestLap`,
`fastestLapTime`, `rank`, `statusId`, dan klasemen akhir. Semua diketahui setelah balapan
atau merupakan sumber target.

## Catatan kualitas data

| Isian | Nilai |
|---|---|
| Jumlah baris setelah merge + filter 2014–2020 | 2827 |
| Jumlah fitur input | 5 |
| Proporsi kelas podium | 0.1464 (414 dari 2827 baris; kelas bukan podium 0.8536 / 2413 baris) |
| Nilai kosong pada fitur | driver_form 27 baris; constructor_form 8 baris; fitur lain 0 |
| Penanganan nilai kosong | imputasi median di dalam Pipeline (data latih saja) |
