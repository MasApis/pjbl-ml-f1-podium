"""Demo Streamlit prediksi podium F1. Jalankan dari akar repo:
streamlit run app/app.py
"""
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="Prediksi Podium F1", page_icon="🏁", layout="centered")
st.title("Prediksi Peluang Podium Formula 1")
st.caption("Decision Tree era hybrid 2014–2020 · data uji 2019–2020 ROC-AUC 0,9287 · F1 0,6516")
st.write("Masukkan informasi yang tersedia **sebelum balapan**. Model memperkirakan peluang "
         "pembalap finis posisi 1–3. Hasil balapan, poin, dan status finis tidak dipakai.")

model = joblib.load(ROOT / "models" / "decision_tree.joblib")
options = pd.read_csv(ROOT / "models" / "options.csv")
teams = sorted(options["constructor"].unique())
circuits = options[["circuitId", "circuit", "country"]].drop_duplicates().sort_values("circuit")
circuit_labels = [f"{r.circuit} ({r.country})" for r in circuits.itertuples()]

col1, col2 = st.columns(2)
with col1:
    grid = st.number_input("Posisi start (grid)", min_value=1, max_value=21, value=3, step=1)
    driver_form = st.number_input("Performa pembalap: rasio podium 5 balapan sebelumnya",
                                  min_value=0.0, max_value=1.0, value=0.40, step=0.05)
    constructor = st.selectbox("Tim", teams, index=teams.index("Mercedes") if "Mercedes" in teams else 0)
with col2:
    constructor_form = st.number_input("Performa tim: rasio podium 5 balapan sebelumnya",
                                       min_value=0.0, max_value=1.0, value=0.60, step=0.05)
    circuit_label = st.selectbox("Sirkuit", circuit_labels)
circuit_id = int(circuits.iloc[circuit_labels.index(circuit_label)]["circuitId"])

if st.button("Prediksi podium", type="primary"):
    x = pd.DataFrame([{"grid": grid, "driver_form": driver_form,
                       "constructor_form": constructor_form,
                       "constructor": constructor, "circuitId": circuit_id}])
    prob = float(model.predict_proba(x)[0, 1])
    st.metric("Peluang podium", f"{prob:.1%}")
    st.success("Kelas prediksi: PODIUM" if prob >= 0.5 else "Kelas prediksi: BUKAN PODIUM")
    st.write("Faktor terpenting model adalah performa tim lima balapan sebelumnya "
             "(importance 0,737) dan posisi start (0,233). Peluang ini estimasi pola historis "
             "2014–2020, bukan kepastian hasil balapan.")

with st.expander("Cara kerja singkat"):
    st.write("Decision Tree membagi data berulang kali dengan pertanyaan jika–maka, misalnya "
             "seberapa kuat performa tim terakhir dan dari posisi berapa pembalap start. "
             "Parameter final: criterion entropy, max_depth 5, min_samples_leaf 50. "
             "Model dilatih pada 2014–2018 dan diuji pada 2019–2020.")
