"""Pembagian waktu dan pra-pemrosesan dalam Pipeline (anti-kebocoran)."""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from src.features import CAT, FEATURES, NUM

def time_split(df):
    train = df[df["year"] <= 2018].copy()
    test = df[df["year"] >= 2019].copy()
    assert train["year"].max() < test["year"].min()
    return train, test, train[FEATURES], train["podium"], test[FEATURES], test["podium"]

def make_preprocessor(scale=False):
    num_steps = [("imp", SimpleImputer(strategy="median"))]
    if scale:
        num_steps.append(("sc", StandardScaler()))
    return ColumnTransformer([
        ("num", Pipeline(num_steps), NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT),
    ])
