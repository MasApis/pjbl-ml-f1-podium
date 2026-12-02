# Angka untuk Formulir Pendaftaran

> Angka berikut dihitung dari snapshot Kaggle yang diverifikasi pada T-02,
> dibatasi era hybrid 2014–2020, dan disalin apa adanya dari keluaran
> `python scripts/cek_dataset.py`.

## Perintah

Jalankan dari akar repositori:

```powershell
python scripts/cek_dataset.py
```

## Output nyata

```text
shape setelah merge + filter 2014-2020 : (2827, 9)
jumlah baris                           : 2827
jumlah fitur input                     : 5 -> ['grid', 'driver_form', 'constructor_form', 'constructor', 'circuitId']
proporsi podium                        : 0.1464
jumlah per kelas                       : {0: 2413, 1: 414}
rentang tahun                          : 2014-2020

OK: syarat minimal (500 baris, 5 fitur) dan anti-kebocoran terpenuhi.
```

## Ringkasan untuk formulir

| Isian | Nilai |
|---|---|
| Jumlah baris | 2827 |
| Jumlah fitur input | 5 |
| Daftar fitur input | `grid`, `driver_form`, `constructor_form`, `constructor`, `circuitId` |
| Variabel target | `podium` |
| Proporsi kelas podium | 0.1464 (414 dari 2827 baris) |
| Proporsi kelas bukan podium | 0.8536 (2413 dari 2827 baris) |
| Rentang tahun data | 2014–2020 |

Kategori target `podium = 1` dihitung saat pos finis `positionOrder <= 3`;
seluruh baris selain itu diberi `podium = 0`.
