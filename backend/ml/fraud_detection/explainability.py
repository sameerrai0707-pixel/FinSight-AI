import os
import joblib
import shap
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split


# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

print("Loading dataset...")

df = pd.read_csv("data/raw/creditcard.csv")
df = df.drop_duplicates()

X = df.drop(columns=["Class"])
y = df["Class"]


# --------------------------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------------------------

print("Loading trained fraud detection model...")

bundle = joblib.load(
    "models/fraud_detection/fraud_detection_bundle.pkl"
)

model = bundle["model"]
scaler = bundle["scaler"]


# --------------------------------------------------
# 3. PREPARE TEST DATA
# --------------------------------------------------

_, X_temp, _, y_temp = train_test_split(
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

# Use a sample to reduce SHAP computation time
X_sample = X_test.sample(
    n=min(1000, len(X_test)),
    random_state=42
)

X_sample_scaled = scaler.transform(X_sample)


# --------------------------------------------------
# 4. CREATE SHAP EXPLAINER
# --------------------------------------------------

print("\nCreating SHAP explainer...")

explainer = shap.TreeExplainer(model)

shap_values = explainer.shap_values(X_sample_scaled)

print("SHAP values calculated!")


# --------------------------------------------------
# 5. SAVE OUTPUTS
# --------------------------------------------------

output_dir = "reports/fraud_detection"

os.makedirs(output_dir, exist_ok=True)


# --------------------------------------------------
# 6. GLOBAL FEATURE IMPORTANCE
# --------------------------------------------------

print("\nGenerating SHAP summary plot...")

plt.figure()

shap.summary_plot(
    shap_values,
    X_sample,
    show=False,
    max_display=20
)

plt.tight_layout()

plt.savefig(
    f"{output_dir}/shap_summary.png",
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 7. SHAP BAR PLOT
# --------------------------------------------------

print("Generating feature importance plot...")

plt.figure()

shap.summary_plot(
    shap_values,
    X_sample,
    plot_type="bar",
    show=False,
    max_display=20
)

plt.tight_layout()

plt.savefig(
    f"{output_dir}/shap_feature_importance.png",
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 8. SAVE FEATURE IMPORTANCE CSV
# --------------------------------------------------

importance = pd.DataFrame({
    "Feature": X.columns,
    "Mean_Absolute_SHAP": abs(shap_values).mean(axis=0)
})

importance = importance.sort_values(
    by="Mean_Absolute_SHAP",
    ascending=False
)

importance.to_csv(
    f"{output_dir}/shap_feature_importance.csv",
    index=False
)


# --------------------------------------------------
# 9. INDIVIDUAL TRANSACTION EXPLANATION
# --------------------------------------------------

print("\nGenerating individual transaction explanation...")

single_transaction = X_sample.iloc[[0]]

single_transaction_scaled = scaler.transform(
    single_transaction
)

single_shap_values = explainer.shap_values(
    single_transaction_scaled
)

prediction_probability = model.predict_proba(
    single_transaction_scaled
)[0][1]

threshold = bundle["threshold"]

prediction = int(prediction_probability >= threshold)

print("\nTransaction Analysis")
print("--------------------")

print("Fraud Probability:", round(prediction_probability, 4))
print("Prediction:", "FRAUD" if prediction == 1 else "LEGITIMATE")
print("Threshold:", round(threshold, 4))


# Waterfall plot
single_explanation = shap.Explanation(
    values=single_shap_values[0],
    base_values=explainer.expected_value,
    data=single_transaction_scaled[0],
    feature_names=X.columns.tolist()
)

shap.plots.waterfall(
    single_explanation,
    max_display=15,
    show=False
)

plt.savefig(
    f"{output_dir}/individual_transaction_explanation.png",
    bbox_inches="tight"
)

plt.close()


print("\nTop 10 Important Features:")
print(importance.head(10).to_string(index=False))

print("\nSHAP EXPLAINABILITY COMPLETED!")