import os
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    classification_report,
    confusion_matrix
)

from xgboost import XGBClassifier
from imblearn.under_sampling import RandomUnderSampler


# ============================================================
# 1. PATHS
# ============================================================

DATA_PATH = "data/raw/creditcard.csv"
REPORT_DIR = "reports/fraud_detection"

os.makedirs(REPORT_DIR, exist_ok=True)


# ============================================================
# 2. LOAD DATA
# ============================================================

print("Loading dataset...")

df = pd.read_csv(DATA_PATH)

df.drop_duplicates(inplace=True)

X = df.drop(columns=["Class"])
y = df["Class"]

print("\nDataset shape:", df.shape)
print("\nClass distribution:")
print(y.value_counts())


# ============================================================
# 3. TRAIN-TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================================
# 4. SCALING
# ============================================================

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


# ============================================================
# 5. MODEL DEFINITIONS
# ============================================================

models = {

    "Logistic Regression": LogisticRegression(
        max_iter=2000,
        class_weight="balanced"
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        min_samples_split=5,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ),

    "XGBoost": XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1
    )
}


# ============================================================
# 6. MODEL TRAINING AND EVALUATION
# ============================================================

results = []

for name, model in models.items():

    print("\n" + "=" * 60)
    print("TRAINING:", name)
    print("=" * 60)

    model.fit(X_train_scaled, y_train)

    predictions = model.predict(X_test_scaled)

    probabilities = model.predict_proba(X_test_scaled)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)
    roc_auc = roc_auc_score(y_test, probabilities)
    pr_auc = average_precision_score(y_test, probabilities)

    print("Accuracy:", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))
    print("ROC-AUC:", round(roc_auc, 4))
    print("PR-AUC:", round(pr_auc, 4))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1": f1,
        "ROC_AUC": roc_auc,
        "PR_AUC": pr_auc
    })


# ============================================================
# 7. UNDERSAMPLING EXPERIMENT
# ============================================================

print("\n" + "=" * 60)
print("TRAINING RANDOM FOREST WITH UNDERSAMPLING")
print("=" * 60)

undersampler = RandomUnderSampler(random_state=42)

X_train_under, y_train_under = undersampler.fit_resample(
    X_train_scaled,
    y_train
)

under_model = RandomForestClassifier(
    n_estimators=300,
    min_samples_split=5,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

under_model.fit(X_train_under, y_train_under)

under_predictions = under_model.predict(X_test_scaled)

under_probabilities = under_model.predict_proba(X_test_scaled)[:, 1]

under_results = {
    "Model": "Random Forest Undersampling",
    "Accuracy": accuracy_score(y_test, under_predictions),
    "Precision": precision_score(y_test, under_predictions, zero_division=0),
    "Recall": recall_score(y_test, under_predictions, zero_division=0),
    "F1": f1_score(y_test, under_predictions, zero_division=0),
    "ROC_AUC": roc_auc_score(y_test, under_probabilities),
    "PR_AUC": average_precision_score(y_test, under_probabilities)
}

results.append(under_results)


# ============================================================
# 8. MODEL COMPARISON
# ============================================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="PR_AUC",
    ascending=False
)

print("\n" + "=" * 60)
print("FRAUD MODEL COMPARISON")
print("=" * 60)

print(results_df.to_string(index=False))

results_df.to_csv(
    f"{REPORT_DIR}/model_comparison.csv",
    index=False
)

print("\nModel comparison saved successfully!")