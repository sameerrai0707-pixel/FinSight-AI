import joblib
import pandas as pd

# ============================================================
# 1. LOAD SAVED MODEL
# ============================================================

MODEL_PATH = "models/credit_risk/credit_risk_pipeline.pkl"

pipeline = joblib.load(MODEL_PATH)


# ============================================================
# 2. PREDICTION FUNCTION
# ============================================================

def predict_credit_risk(applicant):

    applicant_df = pd.DataFrame([applicant])

    probability = pipeline.predict_proba(applicant_df)[0][1]

    prediction = int(probability >= 0.5)

    if probability < 0.30:
        risk_level = "LOW"
    elif probability < 0.60:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return {
        "default_probability": round(float(probability), 4),
        "default_percentage": round(float(probability * 100), 2),
        "prediction": prediction,
        "prediction_label": (
            "Potential Default" if prediction == 1
            else "No Default Predicted"
        ),
        "risk_level": risk_level
    }


# ============================================================
# 3. SAMPLE APPLICANTS
# ============================================================

if __name__ == "__main__":

    applicants = [
        {
            "person_age": 25,
            "person_income": 35000,
            "person_home_ownership": "RENT",
            "person_emp_length": 2.0,
            "loan_intent": "PERSONAL",
            "loan_grade": "C",
            "loan_amnt": 8000,
            "loan_int_rate": 14.5,
            "loan_percent_income": 0.23,
            "cb_person_default_on_file": "N",
            "cb_person_cred_hist_length": 3
        },
        {
            "person_age": 40,
            "person_income": 120000,
            "person_home_ownership": "OWN",
            "person_emp_length": 15.0,
            "loan_intent": "HOMEIMPROVEMENT",
            "loan_grade": "A",
            "loan_amnt": 10000,
            "loan_int_rate": 7.5,
            "loan_percent_income": 0.08,
            "cb_person_default_on_file": "N",
            "cb_person_cred_hist_length": 15
        }
    ]

    for i, applicant in enumerate(applicants, start=1):

        result = predict_credit_risk(applicant)

        print("\n" + "=" * 50)
        print(f"APPLICANT {i}")
        print("=" * 50)

        for key, value in result.items():
            print(f"{key}: {value}")