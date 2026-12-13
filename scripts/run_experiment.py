"""Jalankan seluruh eksperimen PjBL: EDA, CV, tuning, evaluasi, analisis.

Semua angka laporan berasal dari keluaran skrip ini di reports/tables dan
reports/figures. Data uji 2019-2020 hanya dipakai pada evaluasi final.
"""
import json
from pathlib import Path
import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, PrecisionRecallDisplay,
                             RocCurveDisplay, accuracy_score, classification_report,
                             confusion_matrix, f1_score, precision_score,
                             recall_score, roc_auc_score)
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit, cross_validate, validation_curve
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.features import FEATURES, NUM, build_dataset
from src.split import make_preprocessor, time_split
from src.from_scratch_tree import build as build_scratch, predict_proba as scratch_proba

TAB = ROOT / "reports" / "tables"; FIG = ROOT / "reports" / "figures"
TAB.mkdir(parents=True, exist_ok=True); FIG.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid")
df = build_dataset()
train, test, X_train, y_train, X_test, y_test = time_split(df)

# Dataset bersih yang dapat ditunjukkan ke dosen (tanpa kolom hasil balapan).
clean = df[["year", "round", "race_name", "circuit", "country", "driverRef", "constructor",
            "grid", "driver_form", "constructor_form", "circuitId", "podium"]].copy()
clean.to_csv(ROOT / "data" / "dataset_bersih_2014_2020.csv", index=False)

summary = {
    "rows": int(len(df)), "podium": int(df.podium.sum()),
    "podium_rate": float(df.podium.mean()),
    "train_rows": int(len(train)), "test_rows": int(len(test)),
    "train_podium_rate": float(y_train.mean()), "test_podium_rate": float(y_test.mean()),
    "missing": {c: int(df[c].isna().sum()) for c in FEATURES + ["podium"]},
    "constructors": int(df.constructor.nunique()), "circuits": int(df.circuitId.nunique()),
    "drivers": int(df.driverId.nunique()), "races": int(df.raceId.nunique()),
}

# ---------- EDA tables & figures ----------
eda = {
    "distribusi_target.csv": df.podium.value_counts().rename_axis("podium").reset_index(name="jumlah")
        .assign(proporsi=lambda d: d.jumlah / d.jumlah.sum()),
    "podium_per_grid.csv": df.groupby("grid").podium.agg(["mean", "count", "sum"]).reset_index()
        .rename(columns={"mean": "rasio_podium", "count": "jumlah", "sum": "podium"}),
    "podium_per_tim.csv": df.groupby("constructor").podium.agg(["mean", "count", "sum"]).reset_index()
        .rename(columns={"mean": "rasio_podium", "count": "jumlah", "sum": "podium"})
        .sort_values("rasio_podium", ascending=False),
    "podium_per_tahun.csv": df.groupby("year").podium.agg(["mean", "count", "sum"]).reset_index()
        .rename(columns={"mean": "rasio_podium", "count": "jumlah", "sum": "podium"}),
    "statistik_deskriptif.csv": df[NUM + ["podium"]].describe().T.reset_index().rename(columns={"index": "kolom"}),
    "korelasi_numerik.csv": df[NUM + ["podium"]].corr().reset_index().rename(columns={"index": "kolom"}),
    "data_hilang.csv": df[FEATURES + ["podium"]].isna().sum().rename_axis("kolom").reset_index(name="jumlah_kosong"),
}
for name, table in eda.items():
    table.to_csv(TAB / name, index=False)
summary["corr_grid_podium"] = float(df[["grid", "podium"]].corr().iloc[0, 1])
summary["corr_driver_form_podium"] = float(df[["driver_form", "podium"]].corr().iloc[0, 1])
summary["corr_constructor_form_podium"] = float(df[["constructor_form", "podium"]].corr().iloc[0, 1])
summary["top_constructor"] = eda["podium_per_tim.csv"].iloc[0].to_dict()
summary["grid_1_rate"] = float(df.loc[df.grid == 1, "podium"].mean())
summary["grid_top5_rate"] = float(df.loc[df.grid <= 5, "podium"].mean())
summary["grid_over10_rate"] = float(df.loc[df.grid > 10, "podium"].mean())

fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
sns.countplot(x="podium", data=df, ax=axes[0]); axes[0].set_title("Distribusi target podium")
eda["podium_per_grid.csv"].plot.bar(x="grid", y="rasio_podium", ax=axes[1], legend=False)
axes[1].set_title("Rasio podium per posisi start"); axes[1].set_ylabel("rasio podium")
top = eda["podium_per_tim.csv"].head(10).iloc[::-1]
axes[2].barh(top.constructor, top.rasio_podium); axes[2].set_title("10 tim rasio podium tertinggi")
plt.tight_layout(); plt.savefig(FIG / "eda_utama.png", dpi=200); plt.close()
fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
for ax, col in zip(axes, NUM):
    sns.boxplot(y=df[col], ax=ax); ax.set_title(col)
plt.tight_layout(); plt.savefig(FIG / "boxplot_fitur_numerik.png", dpi=200); plt.close()

# ---------- Models, CV, tuning ----------
models = {
    "Dummy": Pipeline([("pre", make_preprocessor(False)),
                       ("clf", DummyClassifier(strategy="most_frequent"))]),
    "Logistic Regression": Pipeline([("pre", make_preprocessor(True)),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42))]),
    "Decision Tree (default)": Pipeline([("pre", make_preprocessor(False)),
        ("clf", DecisionTreeClassifier(class_weight="balanced", random_state=42))]),
}
cv = TimeSeriesSplit(n_splits=4)
cv_rows = []
for name, model in models.items():
    scores = cross_validate(model, X_train, y_train, cv=cv,
                            scoring=["roc_auc", "f1", "recall", "precision", "accuracy"])
    row = {"model": name}
    for metric in ["roc_auc", "f1", "recall", "precision", "accuracy"]:
        row[metric] = float(scores[f"test_{metric}"].mean())
        row[metric + "_std"] = float(scores[f"test_{metric}"].std())
    cv_rows.append(row)
cv_table = pd.DataFrame(cv_rows); cv_table.to_csv(TAB / "validasi_silang_awal.csv", index=False)

param_grid = {"clf__max_depth": [3, 4, 5, 6, 8, 10, None],
              "clf__min_samples_leaf": [1, 5, 10, 20, 50],
              "clf__criterion": ["gini", "entropy"],
              "clf__ccp_alpha": [0.0, 0.001, 0.005]}
gs = GridSearchCV(models["Decision Tree (default)"], param_grid, scoring="roc_auc",
                  cv=cv, n_jobs=2, refit=True).fit(X_train, y_train)
grid = pd.DataFrame(gs.cv_results_).sort_values("rank_test_score")
grid[["params", "mean_test_score", "std_test_score", "rank_test_score"]].head(10) \
    .to_csv(TAB / "gridsearch_top10.csv", index=False)
gs_lr = GridSearchCV(models["Logistic Regression"], {"clf__C": [0.01, 0.1, 1, 10, 100]},
                     scoring="roc_auc", cv=cv, n_jobs=2).fit(X_train, y_train)
pd.DataFrame(gs_lr.cv_results_)[["params", "mean_test_score", "std_test_score", "rank_test_score"]] \
    .sort_values("rank_test_score").to_csv(TAB / "tuning_logistic_regression.csv", index=False)
summary["best_dt_params"] = {k: (None if v is None else float(v) if isinstance(v, float) else v)
                             for k, v in gs.best_params_.items()}
summary["best_dt_cv_auc"] = float(gs.best_score_)
summary["best_lr_params"] = gs_lr.best_params_; summary["best_lr_cv_auc"] = float(gs_lr.best_score_)

depths = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20]
tr, va = validation_curve(models["Decision Tree (default)"], X_train, y_train,
                          param_name="clf__max_depth", param_range=depths,
                          scoring="roc_auc", cv=cv, n_jobs=2)
pd.DataFrame({"max_depth": depths, "auc_latih": tr.mean(1), "auc_validasi": va.mean(1),
              "auc_validasi_std": va.std(1)}).to_csv(TAB / "kurva_validasi_max_depth.csv", index=False)
plt.figure(figsize=(7, 4.2)); plt.plot(depths, tr.mean(1), marker="o", label="latih")
plt.plot(depths, va.mean(1), marker="o", label="validasi")
plt.xlabel("max_depth"); plt.ylabel("ROC-AUC"); plt.title("Kurva validasi max_depth"); plt.legend()
plt.tight_layout(); plt.savefig(FIG / "kurva_validasi_max_depth.png", dpi=200); plt.close()

# ---------- Final test evaluation (once, after tuning locked) ----------
models["Dummy"].fit(X_train, y_train)
final = {"Dummy": models["Dummy"], "Logistic Regression (tuned)": gs_lr.best_estimator_,
         "Decision Tree (tuned)": gs.best_estimator_}
rows, predictions = [], {}
for name, model in final.items():
    pred = model.predict(X_test); prob = model.predict_proba(X_test)[:, 1]
    predictions[name] = (pred, prob)
    rows.append({"model": name, "accuracy": accuracy_score(y_test, pred),
                 "precision": precision_score(y_test, pred, zero_division=0),
                 "recall": recall_score(y_test, pred), "f1": f1_score(y_test, pred),
                 "roc_auc": roc_auc_score(y_test, prob)})
hasil = pd.DataFrame(rows); hasil.to_csv(TAB / "hasil_uji.csv", index=False)
summary["test_metrics"] = hasil.to_dict("records")
best_dt = gs.best_estimator_
pred, prob = predictions["Decision Tree (tuned)"]
tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
summary["confusion"] = {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)}
summary["auc_train_dt"] = float(roc_auc_score(y_train, best_dt.predict_proba(X_train)[:, 1]))
summary["auc_test_dt"] = float(roc_auc_score(y_test, prob))
(ROOT / "reports" / "classification_report.txt").write_text(
    classification_report(y_test, pred, target_names=["bukan podium", "podium"], digits=4))
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
ConfusionMatrixDisplay.from_predictions(y_test, pred, display_labels=["Bukan", "Podium"],
                                        cmap="Blues", ax=axes[0])
RocCurveDisplay.from_predictions(y_test, prob, ax=axes[1])
PrecisionRecallDisplay.from_predictions(y_test, prob, ax=axes[2])
plt.tight_layout(); plt.savefig(FIG / "evaluasi_data_uji.png", dpi=200); plt.close()

# ---------- Interpretation & errors ----------
pre = best_dt.named_steps["pre"]; tree = best_dt.named_steps["clf"]
names = list(pre.get_feature_names_out())
imp = pd.Series(tree.feature_importances_, index=names).sort_values(ascending=False)
imp.rename_axis("fitur").reset_index(name="importance").to_csv(TAB / "feature_importance.csv", index=False)
summary["top_features"] = imp.head(10).to_dict()
plt.figure(figsize=(8, 5)); imp.head(15).iloc[::-1].plot.barh()
plt.title("15 fitur terpenting (Decision Tree)"); plt.xlabel("importance")
plt.tight_layout(); plt.savefig(FIG / "feature_importance.png", dpi=200); plt.close()
plt.figure(figsize=(18, 8))
plot_tree(tree, max_depth=3, feature_names=names, class_names=["bukan", "podium"],
          filled=True, fontsize=8)
plt.tight_layout(); plt.savefig(FIG / "pohon_keputusan.png", dpi=200); plt.close()
(ROOT / "reports" / "aturan_pohon.txt").write_text(
    export_text(tree, feature_names=names, max_depth=3))
err = test.copy(); err["prob_podium"] = prob; err["prediksi"] = pred
err["jenis"] = np.select([(err.podium == 1) & (err.prediksi == 0),
                          (err.podium == 0) & (err.prediksi == 1),
                          (err.podium == 1) & (err.prediksi == 1)], ["FN", "FP", "TP"], default="TN")
err.to_csv(TAB / "prediksi_data_uji.csv", index=False)
for kind in ["FN", "FP"]:
    sub = err[err.jenis == kind]
    sub.groupby("constructor").size().sort_values(ascending=False).rename_axis("constructor") \
       .reset_index(name="jumlah").to_csv(TAB / f"kesalahan_{kind.lower()}_per_tim.csv", index=False)
    summary[kind.lower()] = {"jumlah": int(len(sub)), "grid_median": float(sub.grid.median()),
        "grid_mean": float(sub.grid.mean()),
        "tim_terbanyak": sub.constructor.value_counts().head(3).to_dict()}
summary["fn_examples"] = err[err.jenis == "FN"].nsmallest(5, "prob_podium")[
    ["year", "race_name", "driverRef", "constructor", "grid", "prob_podium"]].to_dict("records")
summary["fp_examples"] = err[err.jenis == "FP"].nlargest(5, "prob_podium")[
    ["year", "race_name", "driverRef", "constructor", "grid", "prob_podium"]].to_dict("records")

# ---------- From-scratch comparison (numeric features only) ----------
medians = train[NUM].median()
Xn_train = train[NUM].fillna(medians).to_numpy(); Xn_test = test[NUM].fillna(medians).to_numpy()
scratch = build_scratch(Xn_train, y_train.to_numpy(), max_depth=3, min_leaf=10)
scratch_prob = scratch_proba(scratch, Xn_test)
ref = DecisionTreeClassifier(max_depth=3, min_samples_leaf=10, random_state=42).fit(Xn_train, y_train)
ref_prob = ref.predict_proba(Xn_test)[:, 1]
scratch_table = pd.DataFrame([
    {"model": "Decision Tree dari nol (fitur numerik)", "roc_auc": roc_auc_score(y_test, scratch_prob),
     "f1": f1_score(y_test, (scratch_prob >= 0.5).astype(int))},
    {"model": "DecisionTreeClassifier sklearn (fitur numerik)", "roc_auc": roc_auc_score(y_test, ref_prob),
     "f1": f1_score(y_test, ref.predict(Xn_test))}])
scratch_table.to_csv(TAB / "perbandingan_dari_nol.csv", index=False)
summary["from_scratch"] = scratch_table.to_dict("records")

# ---------- Saved model + demo options ----------
(ROOT / "models").mkdir(exist_ok=True)
joblib.dump(best_dt, ROOT / "models" / "decision_tree.joblib")
options = (df[["constructor", "circuitId", "circuit", "country"]].drop_duplicates()
           .sort_values(["constructor", "circuit"]))
options.to_csv(ROOT / "models" / "options.csv", index=False)
(TAB / "ringkasan_hasil.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False, default=str))
print(hasil.round(4).to_string(index=False))
print("best DT", gs.best_params_, round(gs.best_score_, 4))
print("confusion", summary["confusion"])
