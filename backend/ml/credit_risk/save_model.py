import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from xgboost import XGBClassifier


# ============================================================
# 1. PATHS
# ============================================================

DATA_PATH = "data/raw/credit_risk_dataset.csv"
MODEL_DIR = "models/credit_risk"

os.makedirs(MODEL_DIR, exist_ok=True)


# ============================================================
# 2. LOAD DATA
# ============================================================

df = pd.read_csv(DATA_PATH)
df = df.drop_duplicates()

df = df[
    (df["person_age"] >= 18) &
    (df["person_income"] > 0) &
    (df["loan_amnt"] > 0) &
    (df["person_emp_length"] >= 0) &
    (df["cb_person_cred_hist_length"] >= 0)
].copy()

X = df.drop(columns=["loan_status"])
y = df["loan_status"]


# ============================================================
# 3. FEATURE SELECTION
# ============================================================

categorical_features = X.select_dtypes(
    include=["object", "str"]
).columns.tolist()

numerical_features = X.select_dtypes(
    include=np.number
).columns.tolist()


# ============================================================
# 4. PREPROCESSING
# ============================================================

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numerical_features),
    ("categorical", categorical_pipeline, categorical_features)
])


# ============================================================
# 5. TRAINING
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1
    ))
])

print("Training model...")

pipeline.fit(X_train, y_train)

print("Training complete!")


# ============================================================
# 6. SAVE PIPELINE
# ============================================================

model_path = f"{MODEL_DIR}/credit_risk_pipeline.pkl"

joblib.dump(pipeline, model_path)

print(f"\nPipeline saved successfully: {model_path}")


# ============================================================
# 7. SAVE MODEL METADATA
# ============================================================

metadata = {
    "model": "XGBoost",
    "training_rows": len(X_train),
    "testing_rows": len(X_test),
    "features": X.columns.tolist(),
    "model_version": "1.0"
}

joblib.dump(
    metadata,
    f"{MODEL_DIR}/metadata.pkl"
)

print("Metadata saved successfully!")