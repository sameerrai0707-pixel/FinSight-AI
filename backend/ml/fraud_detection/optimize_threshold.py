import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from xgboost import XGBClassifier

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
    classification_report,
    precision_recall_curve,
    ConfusionMatrixDisplay
)


# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

print("Loading fraud detection dataset...")

df = pd.read_csv("data/raw/creditcard.csv")

df = df.drop_duplicates()

X = df.drop(columns=["Class"])
y = df["Class"]

print("Dataset shape:", df.shape)
print("\nClass distribution:")
print(y.value_counts())


# --------------------------------------------------
# 2. TRAIN / VALIDATION / TEST SPLIT
# --------------------------------------------------

# 70% training, 15% validation, 15% testing

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)


# --------------------------------------------------
# 3. FEATURE SCALING
# --------------------------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)


# --------------------------------------------------
# 4. TRAIN XGBOOST
# --------------------------------------------------

print("\nTraining XGBoost model...")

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

model.fit(X_train_scaled, y_train)

print("Model training completed!")


# --------------------------------------------------
# 5. THRESHOLD OPTIMIZATION ON VALIDATION SET
# --------------------------------------------------

print("\nOptimizing prediction threshold...")

val_probabilities = model.predict_proba(X_val_scaled)[:, 1]

precisions, recalls, thresholds = precision_recall_curve(
    y_val,
    val_probabilities
)

# Calculate F1 for every available threshold.
# The final precision/recall point has no corresponding threshold.

f1_scores = (
    2 * precisions[:-1] * recalls[:-1]
    / (precisions[:-1] + recalls[:-1] + 1e-10)
)

best_index = np.argmax(f1_scores)
best_threshold = thresholds[best_index]

print("\nBest Validation Threshold:", round(best_threshold, 4))
print("Validation Precision:", round(precisions[best_index], 4))
print("Validation Recall:", round(recalls[best_index], 4))
print("Validation F1:", round(f1_scores[best_index], 4))


# --------------------------------------------------
# 6. FINAL EVALUATION ON UNTOUCHED TEST SET
# --------------------------------------------------

print("\nEvaluating on untouched test data...")

test_probabilities = model.predict_proba(X_test_scaled)[:, 1]

# Default threshold
default_predictions = (test_probabilities >= 0.50).astype(int)

# Optimized threshold
optimized_predictions = (
    test_probabilities >= best_threshold
).astype(int)


def evaluate_model(name, predictions):

    print("\n" + "=" * 55)
    print(name)
    print("=" * 55)

    print("Accuracy:", round(
        accuracy_score(y_test, predictions), 4
    ))

    print("Precision:", round(
        precision_score(y_test, predictions, zero_division=0), 4
    ))

    print("Recall:", round(
        recall_score(y_test, predictions, zero_division=0), 4
    ))

    print("F1 Score:", round(
        f1_score(y_test, predictions, zero_division=0), 4
    ))

    print("ROC-AUC:", round(
        roc_auc_score(y_test, test_probabilities), 4
    ))

    print("PR-AUC:", round(
        average_precision_score(y_test, test_probabilities), 4
    ))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))


evaluate_model("DEFAULT THRESHOLD (0.50)", default_predictions)

evaluate_model(
    f"OPTIMIZED THRESHOLD ({best_threshold:.4f})",
    optimized_predictions
)


# --------------------------------------------------
# 7. SAVE OUTPUTS
# --------------------------------------------------

report_dir = "reports/fraud_detection"

os.makedirs(report_dir, exist_ok=True)
os.makedirs("models/fraud_detection", exist_ok=True)


# Save threshold comparison
comparison = pd.DataFrame({
    "Threshold": [0.50, best_threshold],
    "Precision": [
        precision_score(y_test, default_predictions, zero_division=0),
        precision_score(y_test, optimized_predictions, zero_division=0)
    ],
    "Recall": [
        recall_score(y_test, default_predictions, zero_division=0),
        recall_score(y_test, optimized_predictions, zero_division=0)
    ],
    "F1": [
        f1_score(y_test, default_predictions, zero_division=0),
        f1_score(y_test, optimized_predictions, zero_division=0)
    ]
})

comparison.to_csv(
    f"{report_dir}/threshold_comparison.csv",
    index=False
)


# Save confusion matrix plot
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

ConfusionMatrixDisplay.from_predictions(
    y_test,
    default_predictions,
    ax=axes[0],
    colorbar=False
)

axes[0].set_title("Default Threshold: 0.50")

ConfusionMatrixDisplay.from_predictions(
    y_test,
    optimized_predictions,
    ax=axes[1],
    colorbar=False
)

axes[1].set_title(f"Optimized Threshold: {best_threshold:.4f}")

plt.tight_layout()
plt.savefig(f"{report_dir}/threshold_confusion_matrices.png")
plt.close()


# Save precision-recall curve
plt.figure(figsize=(8, 6))

plt.plot(
    recalls,
    precisions,
    label="Validation Precision-Recall Curve"
)

plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("Fraud Detection Precision-Recall Curve")
plt.legend()
plt.grid(True)

plt.savefig(f"{report_dir}/precision_recall_curve.png")
plt.close()


# Save threshold vs F1 plot
plt.figure(figsize=(8, 6))

plt.plot(thresholds, f1_scores)

plt.axvline(
    best_threshold,
    linestyle="--",
    label=f"Best Threshold: {best_threshold:.4f}"
)

plt.xlabel("Threshold")
plt.ylabel("F1 Score")
plt.title("Threshold Optimization")
plt.legend()
plt.grid(True)

plt.savefig(f"{report_dir}/threshold_optimization.png")
plt.close()


# --------------------------------------------------
# 8. SAVE MODEL AND SCALER
# --------------------------------------------------

model_bundle = {
    "model": model,
    "scaler": scaler,
    "threshold": float(best_threshold),
    "features": list(X.columns)
}

joblib.dump(
    model_bundle,
    "models/fraud_detection/fraud_detection_bundle.pkl"
)

print("\nModel bundle saved successfully!")

print("\nGenerated files:")
print("- threshold_comparison.csv")
print("- threshold_confusion_matrices.png")
print("- precision_recall_curve.png")
print("- threshold_optimization.png")
print("- fraud_detection_bundle.pkl")

print("\nTHRESHOLD OPTIMIZATION COMPLETED!")