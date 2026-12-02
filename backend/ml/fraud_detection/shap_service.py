import joblib
import shap
import pandas as pd
import numpy as np

from pathlib import Path


# ============================================================
# 1. MODEL CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[3]

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "fraud_detection"
    / "fraud_detection_bundle.pkl"
)


# ============================================================
# 2. LOAD MODEL AND CREATE EXPLAINER
# ============================================================

print("Loading fraud detection model for SHAP...")

bundle = joblib.load(MODEL_PATH)

model = bundle["model"]
scaler = bundle["scaler"]
threshold = float(bundle["threshold"])
features = bundle["features"]

explainer = shap.TreeExplainer(model)

print("SHAP service initialized!")


# ============================================================
# 3. GENERATE INDIVIDUAL TRANSACTION EXPLANATION
# ============================================================

def explain_transaction(transaction_data):

    # Convert input into DataFrame
    transaction_df = pd.DataFrame(
        [transaction_data]
    )

    # Maintain exact training feature order
    transaction_df = transaction_df[features]

    # Scale transaction
    scaled_data = scaler.transform(
        transaction_df
    )

    # Fraud probability
    probability = float(
        model.predict_proba(scaled_data)[0][1]
    )

    # Fraud prediction
    prediction = int(
        probability >= threshold
    )

    # Calculate SHAP values
    values = explainer.shap_values(
        scaled_data
    )

    # Handle different SHAP output formats
    if isinstance(values, list):

        values = values[1]

    values = np.asarray(values)

    if values.ndim == 3:

        values = values[:, :, 1]

    shap_values = values[0]

    # ========================================================
    # 4. FEATURE CONTRIBUTIONS
    # ========================================================

    contributions = []

    for index, feature in enumerate(features):

        shap_value = float(
            shap_values[index]
        )

        contributions.append({

            "feature": feature,

            "feature_value": float(
                transaction_df.iloc[0][feature]
            ),

            "shap_value": round(
                shap_value, 6
            ),

            "contribution": (
                "Increases model output"
                if shap_value > 0
                else "Decreases model output"
            )

        })

    # Sort by absolute SHAP contribution
    contributions.sort(
        key=lambda item: abs(item["shap_value"]),
        reverse=True
    )

    # ========================================================
    # 5. FINAL RESULT
    # ========================================================

    return {

        "success": True,

        "prediction": (
            "FRAUDULENT"
            if prediction == 1
            else "LEGITIMATE"
        ),

        "fraud_probability": round(
            probability, 6
        ),

        "threshold": round(
            threshold, 4
        ),

        "risk_level": (
            "HIGH"
            if prediction == 1
            else "LOW"
        ),

        "top_contributing_features": (
            contributions[:10]
        )

    }