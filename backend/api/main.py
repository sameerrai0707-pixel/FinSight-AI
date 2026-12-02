from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel, Field

import joblib
import pandas as pd
import numpy as np
import sqlite3
import shap

from pathlib import Path

from backend.ai.financial_analyst.agent import FinancialAgent

from datetime import datetime
import uuid


# ============================================================
# 1. APPLICATION INITIALIZATION
# ============================================================

app = FastAPI(
    title="FinSight AI",
    description="AI-Powered Financial Analytics and Risk Intelligence",
    version="2.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://finsight-frontend-zowu.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# 2. BASE DIRECTORY
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]


# ============================================================
# 3. AI FINANCIAL ANALYST
# ============================================================

financial_analyst = FinancialAgent()


# ============================================================
# 4. CREDIT RISK MODEL
# ============================================================

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "credit_risk"
    / "credit_risk_pipeline.pkl"
)

pipeline = joblib.load(MODEL_PATH)


class LoanApplicant(BaseModel):

    person_age: int = Field(ge=18, le=100)
    person_income: float = Field(gt=0)
    person_home_ownership: str
    person_emp_length: float = Field(ge=0)
    loan_intent: str
    loan_grade: str
    loan_amnt: float = Field(gt=0)
    loan_int_rate: float = Field(gt=0)
    loan_percent_income: float = Field(ge=0)
    cb_person_default_on_file: str
    cb_person_cred_hist_length: float = Field(ge=0)

class TransactionInput(BaseModel):
    customer_id: str = Field(min_length=1, max_length=100)
    transaction_time: datetime
    transaction_type: str
    category: str
    amount: float = Field(gt=0)
    payment_method: str
    merchant: str
    city: str
    device_type: str
    status: str    


# ============================================================
# 5. HOME
# ============================================================

@app.get("/")
def home():

    return {
        "project": "FinSight AI",
        "status": "Online",
        "version": "2.0.0",
        "message": "Financial Intelligence API is running."
    }


# ============================================================
# 6. HEALTH CHECK
# ============================================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "credit_risk_model_loaded": True,
        "fraud_model_loaded": True,
        "shap_available": True
    }


# ============================================================
# 7. CREDIT RISK PREDICTION
# ============================================================

@app.post("/api/v1/credit-risk/predict")
def predict_credit_risk(applicant: LoanApplicant):

    try:

        applicant_df = pd.DataFrame(
            [applicant.model_dump()]
        )

        probability = pipeline.predict_proba(
            applicant_df
        )[0][1]

        prediction = int(probability >= 0.5)

        if probability < 0.30:
            risk_level = "LOW"

        elif probability < 0.60:
            risk_level = "MEDIUM"

        else:
            risk_level = "HIGH"

        return {
            "default_probability": round(
                float(probability), 4
            ),

            "default_percentage": round(
                float(probability * 100), 2
            ),

            "prediction": prediction,

            "prediction_label": (
                "Potential Default"
                if prediction == 1
                else "No Default Predicted"
            ),

            "risk_level": risk_level
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Credit risk prediction failed: {str(e)}"
        )


# ============================================================
# 8. DATABASE CONFIGURATION
# ============================================================

DB_PATH = BASE_DIR / "data" / "fin_sight.db"


def get_db_connection():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    return conn

@app.post("/api/v1/transactions")
def add_transaction(transaction: TransactionInput):

    conn = get_db_connection()

    try:
        cursor = conn.cursor()

        # Read the existing transactions table schema
        cursor.execute("PRAGMA table_info(transactions)")
        columns = cursor.fetchall()

        if not columns:
            raise HTTPException(
                status_code=500,
                detail="Transactions table not found."
            )

        transaction_time = transaction.transaction_time

        # Prepare transaction values
        values = {
            "transaction_id": str(uuid.uuid4()),
            "id": str(uuid.uuid4()),
            "customer_id": transaction.customer_id,
            "transaction_time": transaction_time.isoformat(sep=" "),
            "transaction_type": transaction.transaction_type,
            "category": transaction.category,
            "amount": transaction.amount,
            "payment_method": transaction.payment_method,
            "merchant": transaction.merchant,
            "city": transaction.city,
            "device_type": transaction.device_type,
            "status": transaction.status,
            "year": transaction_time.year,
            "month": transaction_time.month,
            "day": transaction_time.day,
            "day_of_week": transaction_time.weekday(),
            "weekend": int(transaction_time.weekday() >= 5),
            "high_value_transaction": int(transaction.amount >= 25000),
            "is_successful": int(
                transaction.status.lower() == "success"
            ),
            "is_failed": int(
                transaction.status.lower() == "failed"
            )
        }

        insert_columns = []
        insert_values = []

        for column in columns:

            name = column[1]
            column_type = (column[2] or "").upper()
            not_null = column[3]
            default_value = column[4]
            primary_key = column[5]

            # Let SQLite generate an integer primary key
            if primary_key and "INT" in column_type:
                continue

            if name in values:
                insert_columns.append(name)
                insert_values.append(values[name])

            elif not_null and default_value is None and not primary_key:
                raise HTTPException(
                    status_code=400,
                    detail=f"Required database column '{name}' "
                           "has no value or default."
                )

        if not insert_columns:
            raise HTTPException(
                status_code=500,
                detail="No compatible transaction columns found."
            )

        quoted_columns = ", ".join(
            f'"{column}"' for column in insert_columns
        )

        placeholders = ", ".join(
            ["?"] * len(insert_values)
        )

        query = f"""
            INSERT INTO transactions ({quoted_columns})
            VALUES ({placeholders})
        """

        cursor.execute(query, insert_values)

        conn.commit()

        return {
            "success": True,
            "message": "Transaction added successfully!",
            "transaction_id": cursor.lastrowid
        }

    except HTTPException:
        conn.rollback()
        raise

    except Exception as e:
        conn.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Unable to add transaction: {str(e)}"
        )

    finally:
        conn.close()


# ============================================================
# 9. FINANCIAL ANALYTICS
# ============================================================


@app.get("/api/v1/analytics/summary")
def financial_summary():

    conn = get_db_connection()

    query = """
    SELECT
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_transaction,
        SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END)
            AS successful_transactions,
        SUM(CASE WHEN status = 'Failed' THEN 1 ELSE 0 END)
            AS failed_transactions
    FROM transactions
    """

    result = conn.execute(query).fetchone()

    conn.close()

    return dict(result)


@app.get("/api/v1/analytics/status")
def status_analytics():

    conn = get_db_connection()

    query = """
    SELECT
        status,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY status
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/categories")
def category_analytics():

    conn = get_db_connection()

    query = """
    SELECT
        category,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_amount
    FROM transactions
    GROUP BY category
    ORDER BY total_amount DESC
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/debit-credit")
def debit_credit_analytics():

    conn = get_db_connection()

    query = """
    SELECT
        transaction_type,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_amount
    FROM transactions
    GROUP BY transaction_type
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/cities")
def city_analytics():

    conn = get_db_connection()

    query = """
    SELECT
        city,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY city
    ORDER BY total_amount DESC
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/monthly")
def monthly_analytics():

    conn = get_db_connection()

    query = """
    SELECT
        year,
        month,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY year, month
    ORDER BY year, month
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/top-customers")
def top_customers(
    limit: int = Query(default=10, ge=1, le=100)
):

    conn = get_db_connection()

    query = """
    SELECT
        customer_id,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY customer_id
    ORDER BY total_amount DESC
    LIMIT ?
    """

    results = conn.execute(query, (limit,)).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/top-merchants")
def top_merchants(
    limit: int = Query(default=10, ge=1, le=100)
):

    conn = get_db_connection()

    query = """
    SELECT
        merchant,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY merchant
    ORDER BY total_amount DESC
    LIMIT ?
    """

    results = conn.execute(query, (limit,)).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/devices")
def device_analytics():

    conn = get_db_connection()

    query = """
    SELECT
        device_type,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY device_type
    ORDER BY transaction_count DESC
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/failed-transactions")
def failed_transactions():

    conn = get_db_connection()

    query = """
    SELECT *
    FROM transactions
    WHERE status = 'Failed'
    ORDER BY amount DESC
    """

    results = conn.execute(query).fetchall()

    conn.close()

    return [dict(row) for row in results]


@app.get("/api/v1/analytics/high-value-transactions")
def high_value_transactions(
    min_amount: float = Query(default=25000, gt=0)
):

    conn = get_db_connection()

    query = """
    SELECT *
    FROM transactions
    WHERE amount >= ?
    ORDER BY amount DESC
    """

    results = conn.execute(
        query,
        (min_amount,)
    ).fetchall()

    conn.close()

    return [dict(row) for row in results]


# ============================================================
# 10. FRAUD DETECTION MODEL
# ============================================================

FRAUD_MODEL_PATH = (
    BASE_DIR
    / "models"
    / "fraud_detection"
    / "fraud_detection_bundle.pkl"
)

fraud_bundle = joblib.load(FRAUD_MODEL_PATH)

fraud_model = fraud_bundle["model"]

fraud_scaler = fraud_bundle["scaler"]

fraud_threshold = fraud_bundle["threshold"]

fraud_features = fraud_bundle["features"]


# ============================================================
# 11. SHAP CONFIGURATION
# ============================================================

SHAP_BACKGROUND_PATH = (
    BASE_DIR
    / "data"
    / "raw"
    / "creditcard.csv"
)

shap_explainer = None


def get_shap_explainer():

    """
    Initialize the SHAP explainer only once.

    Uses a representative sample from the original
    fraud detection dataset as background data.
    """

    global shap_explainer

    if shap_explainer is not None:

        return shap_explainer

    if not SHAP_BACKGROUND_PATH.exists():

        raise FileNotFoundError(
            f"SHAP background dataset not found: "
            f"{SHAP_BACKGROUND_PATH}"
        )

    print("Initializing SHAP explainer...")

    background_df = pd.read_csv(
        SHAP_BACKGROUND_PATH
    )

    background_df = background_df[fraud_features]

    background_df = background_df.sample(
        n=min(100, len(background_df)),
        random_state=42
    )

    background_scaled = fraud_scaler.transform(
        background_df
    )

    shap_explainer = shap.Explainer(
        fraud_model,
        background_scaled,
        feature_names=fraud_features
    )

    print("SHAP explainer initialized successfully!")

    return shap_explainer


# ============================================================
# 12. FRAUD TRANSACTION INPUT
# ============================================================

class FraudTransaction(BaseModel):

    Time: float

    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float

    Amount: float


# ============================================================
# 13. SHAP EXPLANATION FUNCTION
# ============================================================

def generate_shap_explanation(
    scaled_data,
    transaction_data
):

    explainer = get_shap_explainer()

    shap_result = explainer(
        scaled_data
    )

    shap_values = np.asarray(
        shap_result.values
    )

    base_values = np.asarray(
        shap_result.base_values
    )

    # Handle binary classification output:
    # (samples, features, classes)

    if shap_values.ndim == 3:

        shap_values = shap_values[0, :, 1]

    else:

        shap_values = shap_values[0]

    # Extract base value for fraud class

    if base_values.ndim == 2:

        base_value = float(
            base_values[0, 1]
        )

    elif base_values.ndim == 1:

        base_value = float(
            base_values[0]
        )

    else:

        base_value = float(base_values)

    # Build feature explanation

    explanations = []

    for index, feature in enumerate(fraud_features):

        shap_value = float(
            shap_values[index]
        )

        feature_value = float(
            transaction_data.iloc[0][feature]
        )

        impact = (
            "INCREASES_FRAUD_RISK"
            if shap_value > 0
            else "DECREASES_FRAUD_RISK"
        )

        explanations.append({

            "feature": feature,

            "value": round(
                feature_value, 6
            ),

            "shap_value": round(
                shap_value, 6
            ),

            "impact": impact

        })

    # Sort by absolute SHAP contribution

    explanations.sort(
        key=lambda x: abs(x["shap_value"]),
        reverse=True
    )

    top_features = explanations[:8]

    return {

        "available": True,

        "base_value": round(
            base_value, 6
        ),

        "top_features": top_features,

        "all_features": explanations,

        "explanation": (
            "Positive SHAP values push the model output "
            "toward the fraud class. Negative SHAP values "
            "push it away from the fraud class."
        )

    }


# ============================================================
# 14. FRAUD PREDICTION
# ============================================================

def perform_fraud_prediction(transaction):

    transaction_data = pd.DataFrame(
        [transaction.model_dump()]
    )

    transaction_data = transaction_data[
        fraud_features
    ]

    scaled_data = fraud_scaler.transform(
        transaction_data
    )

    fraud_probability = float(
        fraud_model.predict_proba(
            scaled_data
        )[0][1]
    )

    prediction = int(
        fraud_probability >= fraud_threshold
    )

    result = (
        "FRAUDULENT"
        if prediction == 1
        else "LEGITIMATE"
    )

    return (
        transaction_data,
        scaled_data,
        fraud_probability,
        prediction,
        result
    )


# ============================================================
# 15. FRAUD DETECTION API WITH SHAP
# ============================================================

@app.post("/api/v1/fraud/predict")
def predict_fraud(transaction: FraudTransaction):

    try:

        (
            transaction_data,
            scaled_data,
            fraud_probability,
            prediction,
            result
        ) = perform_fraud_prediction(transaction)

        # Generate SHAP explanation

        try:

            explanation = generate_shap_explanation(
                scaled_data,
                transaction_data
            )

        except Exception as shap_error:

            print(
                f"SHAP explanation error: {shap_error}"
            )

            explanation = {

                "available": False,

                "message": (
                    "Fraud prediction succeeded, "
                    "but SHAP explanation could not be generated."
                )

            }

        return {

            "success": True,

            "prediction": result,

            "fraud_probability": round(
                fraud_probability, 6
            ),

            "fraud_percentage": round(
                fraud_probability * 100, 2
            ),

            "threshold": round(
                float(fraud_threshold), 4
            ),

            "risk_level": (
                "HIGH" if prediction == 1 else "LOW"
            ),

            "message": (
                "Potential fraudulent transaction detected."
                if prediction == 1
                else "No fraud detected by the model."
            ),

            "explanation": explanation

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Fraud prediction failed: {str(e)}"
        )


# ============================================================
# 16. SHAP-ONLY EXPLANATION API
# ============================================================

@app.post("/api/v1/fraud/explain")
def explain_fraud(transaction: FraudTransaction):

    try:

        (
            transaction_data,
            scaled_data,
            fraud_probability,
            prediction,
            result
        ) = perform_fraud_prediction(transaction)

        explanation = generate_shap_explanation(
            scaled_data,
            transaction_data
        )

        return {

            "success": True,

            "prediction": result,

            "fraud_probability": round(
                fraud_probability, 6
            ),

            "explanation": explanation

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"SHAP explanation failed: {str(e)}"
        )


# ============================================================
# 17. AI FINANCIAL ANALYST INPUT
# ============================================================

class AnalystQuestion(BaseModel):

    question: str = Field(
        min_length=3,
        max_length=2000
    )

    session_id: str = Field(
        min_length=1,
        max_length=100
    )


# ============================================================
# 18. AI FINANCIAL ANALYST API
# ============================================================

@app.post("/api/v1/analyst/ask")
def ask_financial_analyst(request: AnalystQuestion):

    try:

        answer = financial_analyst.ask(
            request.question,
            request.session_id
        )

        return {

            "success": True,

            "session_id": request.session_id,

            "question": request.question,

            "answer": answer

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Financial analyst failed: {str(e)}"
        )



class AIChatRequest(BaseModel):
    message: str
    session_id: str = "finsight_user"


@app.post("/api/ai/chat")
def ai_chat(request: AIChatRequest):

    try:
        response = financial_agent.ask(
            question=request.message,
            session_id=request.session_id
        )

        return {
            "success": True,
            "response": response
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

