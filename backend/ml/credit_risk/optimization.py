import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import shap

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    precision_recall_curve,
    roc_curve,
    roc_auc_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)

from xgboost import XGBClassifier


# ============================================================
# 1. PATHS
# ============================================================

DATA_PATH = "data/raw/credit_risk_dataset.csv"
REPORT_DIR = "reports/credit_risk"

os.makedirs(REPORT_DIR, exist_ok=True)


# ============================================================
# 2. LOAD AND CLEAN DATA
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

categorical_features = X.select_dtypes(include=["object", "str"]).columns.tolist()
numerical_features = X.select_dtypes(include=np.number).columns.tolist()


# ============================================================
# 3. PREPROCESSING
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
# 4. TRAIN-TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================================
# 5. TRAIN XGBOOST
# ============================================================

print("\nTraining XGBoost model...")

X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

model = XGBClassifier(
    n_estimators=300,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    eval_metric="logloss",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train_processed, y_train)

print("Training completed!")


# ============================================================
# 6. PROBABILITY PREDICTIONS
# ============================================================

probabilities = model.predict_proba(X_test_processed)[:, 1]

roc_auc = roc_auc_score(y_test, probabilities)

print("\nROC-AUC:", round(roc_auc, 4))


# ============================================================
# 7. THRESHOLD OPTIMIZATION
# ============================================================

precision_values, recall_values, thresholds = precision_recall_curve(
    y_test,
    probabilities
)

f1_values = (
    2 * precision_values[:-1] * recall_values[:-1] /
    (precision_values[:-1] + recall_values[:-1] + 1e-10)
)

best_index = np.argmax(f1_values)
best_threshold = thresholds[best_index]

optimized_predictions = (
    probabilities >= best_threshold
).astype(int)

print("\nBest Threshold:", round(float(best_threshold), 4))

print("\nOptimized Model Metrics:")
print("Precision:", round(precision_score(y_test, optimized_predictions), 4))
print("Recall:", round(recall_score(y_test, optimized_predictions), 4))
print("F1 Score:", round(f1_score(y_test, optimized_predictions), 4))


# ============================================================
# 8. SAVE OPTIMIZED METRICS
# ============================================================

metrics = {
    "Threshold": best_threshold,
    "Accuracy": np.mean(optimized_predictions == y_test),
    "Precision": precision_score(y_test, optimized_predictions),
    "Recall": recall_score(y_test, optimized_predictions),
    "F1": f1_score(y_test, optimized_predictions),
    "ROC_AUC": roc_auc
}

metrics_df = pd.DataFrame([metrics])

metrics_df.to_csv(
    f"{REPORT_DIR}/optimized_metrics.csv",
    index=False
)


# ============================================================
# 9. CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(y_test, optimized_predictions)

plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Non-Default", "Default"],
    yticklabels=["Non-Default", "Default"]
)

plt.title("Optimized XGBoost Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/confusion_matrix.png",
    dpi=300
)

plt.close()


# ============================================================
# 10. ROC CURVE
# ============================================================

fpr, tpr, _ = roc_curve(y_test, probabilities)

plt.figure(figsize=(8, 6))

plt.plot(fpr, tpr, label=f"XGBoost (AUC = {roc_auc:.3f})")
plt.plot([0, 1], [0, 1], linestyle="--")

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")

plt.title("ROC Curve")

plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/roc_curve.png",
    dpi=300
)

plt.close()


# ============================================================
# 11. PRECISION-RECALL CURVE
# ============================================================

plt.figure(figsize=(8, 6))

plt.plot(recall_values, precision_values)

plt.xlabel("Recall")
plt.ylabel("Precision")

plt.title("Precision-Recall Curve")

plt.grid()

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/precision_recall_curve.png",
    dpi=300
)

plt.close()


# ============================================================
# 12. THRESHOLD VS F1
# ============================================================

plt.figure(figsize=(8, 6))

plt.plot(thresholds, f1_values)

plt.axvline(
    best_threshold,
    linestyle="--",
    label=f"Best Threshold = {best_threshold:.3f}"
)

plt.xlabel("Threshold")
plt.ylabel("F1 Score")

plt.title("Threshold Optimization")

plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/threshold_optimization.png",
    dpi=300
)

plt.close()


# ============================================================
# 13. SHAP EXPLAINABILITY
# ============================================================

print("\nGenerating SHAP explanations...")

feature_names = preprocessor.get_feature_names_out()

X_test_df = pd.DataFrame(
    X_test_processed,
    columns=feature_names
)

sample_size = min(500, len(X_test_df))

X_shap = X_test_df.sample(
    sample_size,
    random_state=42
)

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X_shap)

plt.figure()

shap.summary_plot(
    shap_values,
    X_shap,
    show=False
)

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/shap_summary.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ============================================================
# 14. SHAP FEATURE IMPORTANCE
# ============================================================

mean_shap = np.abs(shap_values).mean(axis=0)

shap_importance = pd.DataFrame({
    "Feature": feature_names,
    "Mean_SHAP_Value": mean_shap
})

shap_importance = shap_importance.sort_values(
    "Mean_SHAP_Value",
    ascending=False
)

shap_importance.to_csv(
    f"{REPORT_DIR}/shap_feature_importance.csv",
    index=False
)


# ============================================================
# 15. BASIC GROUP-LEVEL FAIRNESS ANALYSIS
# ============================================================

print("\nPerforming group-level analysis...")

fairness_df = X_test.copy()

fairness_df["Actual"] = y_test.values
fairness_df["Predicted"] = optimized_predictions
fairness_df["Probability"] = probabilities

group_column = "person_home_ownership"

fairness_results = []

for group, group_data in fairness_df.groupby(group_column):

    if group_data["Actual"].nunique() < 2:
        group_auc = np.nan
    else:
        group_auc = roc_auc_score(
            group_data["Actual"],
            group_data["Probability"]
        )

    fairness_results.append({
        "Group": group,
        "Samples": len(group_data),
        "Actual_Default_Rate": group_data["Actual"].mean(),
        "Predicted_Default_Rate": group_data["Predicted"].mean(),
        "Precision": precision_score(
            group_data["Actual"],
            group_data["Predicted"],
            zero_division=0
        ),
        "Recall": recall_score(
            group_data["Actual"],
            group_data["Predicted"],
            zero_division=0
        ),
        "ROC_AUC": group_auc
    })

fairness_df_results = pd.DataFrame(fairness_results)

fairness_df_results.to_csv(
    f"{REPORT_DIR}/group_analysis.csv",
    index=False
)


# ============================================================
# 16. SAVE CLASSIFICATION REPORT
# ============================================================

report = classification_report(
    y_test,
    optimized_predictions,
    output_dict=True
)

pd.DataFrame(report).transpose().to_csv(
    f"{REPORT_DIR}/classification_report.csv"
)


# ============================================================
# 17. FINAL OUTPUT
# ============================================================

print("\n" + "=" * 60)
print("OPTIMIZATION COMPLETE")
print("=" * 60)

print("\nOptimized Metrics:")
print(metrics_df.to_string(index=False))

print("\nTop 15 SHAP Features:")
print(shap_importance.head(15).to_string(index=False))

print("\nGroup-Level Analysis:")
print(fairness_df_results.to_string(index=False))

print(f"\nAll reports saved inside: {REPORT_DIR}")