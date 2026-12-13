"""Pembuatan tabel analisis dan fitur anti-kebocoran untuk prediksi podium F1."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FEATURES = ["grid", "driver_form", "constructor_form", "constructor", "circuitId"]
NUM = ["grid", "driver_form", "constructor_form"]
CAT = ["constructor", "circuitId"]
FORBIDDEN = ["position", "positionOrder", "points", "laps", "time", "milliseconds",
             "fastestLap", "fastestLapTime", "rank", "statusId"]

def _read(name):
    return pd.read_csv(RAW / name, na_values=["\\N"])

def build_dataset(start=2014, end=2020):
    """Satu baris = satu pembalap pada satu balapan.

    Fitur riwayat dihitung dari seluruh riwayat sebelum filter era, selalu dengan
    shift(1), sehingga hasil balapan yang sedang diprediksi tidak pernah dipakai.
    constructor_form diagregasi per balapan lebih dulu agar hasil rekan setim pada
    balapan yang sama tidak bocor ke baris pembalap lain.
    """
    results = _read("results.csv")[["raceId", "driverId", "constructorId", "grid", "positionOrder"]]
    races = _read("races.csv")[["raceId", "year", "round", "circuitId", "name"]].rename(columns={"name": "race_name"})
    constructors = _read("constructors.csv")[["constructorId", "name"]].rename(columns={"name": "constructor"})
    circuits = _read("circuits.csv")[["circuitId", "name", "country"]].rename(columns={"name": "circuit"})
    drivers = _read("drivers.csv")[["driverId", "driverRef"]]
    df = (results.merge(races, on="raceId", how="inner")
          .merge(constructors, on="constructorId", how="left")
          .merge(circuits, on="circuitId", how="left")
          .merge(drivers, on="driverId", how="left")
          .sort_values(["year", "round", "grid"]).reset_index(drop=True))
    df["podium"] = (df["positionOrder"] <= 3).astype(int)
    df["grid"] = df["grid"].replace(0, 21)  # 0 = start dari pit lane
    form = lambda s: s.shift(1).rolling(5, min_periods=1).mean()
    df["driver_form"] = df.groupby("driverId")["podium"].transform(form)
    team = (df.groupby(["constructorId", "raceId", "year", "round"], as_index=False)["podium"]
            .mean().sort_values(["year", "round"]))
    team["constructor_form"] = team.groupby("constructorId")["podium"].transform(form)
    df = df.merge(team[["constructorId", "raceId", "constructor_form"]],
                  on=["constructorId", "raceId"], how="left")
    df = df[df["year"].between(start, end)].sort_values(["year", "round", "grid"]).reset_index(drop=True)
    assert not set(FORBIDDEN) & set(FEATURES)
    return df

if __name__ == "__main__":
    data = build_dataset()
    print(data.shape)
    print(data[FEATURES + ["podium"]].isna().sum().to_dict())
    print(data["podium"].value_counts().to_dict())
