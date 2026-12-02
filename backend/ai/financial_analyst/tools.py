import sqlite3
import json
from pathlib import Path

from langchain_core.tools import tool


# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[3]

DB_PATH = BASE_DIR / "data" / "fin_sight.db"


def get_connection():

    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DB_PATH}"
        )

    connection = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True
    )

    connection.row_factory = sqlite3.Row

    return connection


def execute_query(query, params=()):

    connection = get_connection()

    try:
        cursor = connection.execute(query, params)
        results = [dict(row) for row in cursor.fetchall()]

        return results

    finally:
        connection.close()


# --------------------------------------------------
# TOOL 1: TRANSACTION SUMMARY
# --------------------------------------------------

@tool
def get_transaction_summary():
    """
    Retrieves total transactions, total transaction amount,
    average transaction amount and unique customers.
    """

    query = """
        SELECT
            COUNT(*) AS total_transactions,
            ROUND(SUM(amount), 2) AS total_amount,
            ROUND(AVG(amount), 2) AS average_amount,
            COUNT(DISTINCT customer_id) AS unique_customers
        FROM transactions
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 2: TRANSACTION STATUS
# --------------------------------------------------

@tool
def get_transaction_status():
    """
    Retrieves successful and failed transaction counts.
    """

    query = """
        SELECT
            status,
            COUNT(*) AS transaction_count
        FROM transactions
        GROUP BY status
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 3: CATEGORY ANALYSIS
# --------------------------------------------------

@tool
def get_category_analysis():
    """
    Retrieves transaction counts and total amounts
    for different financial categories.
    """

    query = """
        SELECT
            category,
            COUNT(*) AS transaction_count,
            ROUND(SUM(amount), 2) AS total_amount
        FROM transactions
        GROUP BY category
        ORDER BY total_amount DESC
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 4: MONTHLY ANALYSIS
# --------------------------------------------------

@tool
def get_monthly_analysis():
    """
    Retrieves monthly transaction counts and amounts.
    """

    query = """
        SELECT
            strftime('%Y-%m', transaction_date) AS month,
            COUNT(*) AS transaction_count,
            ROUND(SUM(amount), 2) AS total_amount
        FROM transactions
        GROUP BY month
        ORDER BY month
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 5: CITY ANALYSIS
# --------------------------------------------------

@tool
def get_city_analysis():
    """
    Retrieves transaction statistics for different cities.
    """

    query = """
        SELECT
            city,
            COUNT(*) AS transaction_count,
            ROUND(SUM(amount), 2) AS total_amount
        FROM transactions
        GROUP BY city
        ORDER BY total_amount DESC
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 6: TOP CUSTOMERS
# --------------------------------------------------

@tool
def get_top_customers():
    """
    Retrieves the top 10 customers by total transaction amount.
    """

    query = """
        SELECT
            customer_id,
            COUNT(*) AS transaction_count,
            ROUND(SUM(amount), 2) AS total_amount
        FROM transactions
        GROUP BY customer_id
        ORDER BY total_amount DESC
        LIMIT 10
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 7: TOP MERCHANTS
# --------------------------------------------------

@tool
def get_top_merchants():
    """
    Retrieves the top 10 merchants by transaction amount.
    """

    query = """
        SELECT
            merchant,
            COUNT(*) AS transaction_count,
            ROUND(SUM(amount), 2) AS total_amount
        FROM transactions
        GROUP BY merchant
        ORDER BY total_amount DESC
        LIMIT 10
    """

    return json.dumps(execute_query(query))


# --------------------------------------------------
# TOOL 8: HIGH-VALUE TRANSACTIONS
# --------------------------------------------------

@tool
def get_high_value_transactions():
    """
    Retrieves transactions with amounts of 10000 or more.
    This is an illustrative threshold for the demo.
    """

    query = """
        SELECT
            transaction_id,
            customer_id,
            amount,
            category,
            city,
            transaction_date
        FROM transactions
        WHERE amount >= ?
        ORDER BY amount DESC
        LIMIT 20
    """

    return json.dumps(
        execute_query(query, (10000,))
    )

# --------------------------------------------------
# TOOL 9: FRAUD DETECTION ANALYSIS
# --------------------------------------------------

@tool
def analyze_fraud_transaction(transaction_json: str):
    """
    Analyzes a transaction using the existing trained
    fraud detection ML model.

    Accepts transaction features as a JSON string.
    Returns fraud prediction, probability and risk level.
    """

    try:

        transaction_data = json.loads(transaction_json)

        # Import existing fraud detection pipeline
        from backend.api.main import (
            FraudTransaction,
            predict_fraud
        )

        # Validate transaction data
        transaction = FraudTransaction(**transaction_data)

        # Execute existing ML prediction
        result = predict_fraud(transaction)

        return json.dumps(result)

    except Exception as error:

        return json.dumps({
            "success": False,
            "error": str(error)
        })

# --------------------------------------------------
# REGISTER ALL TOOLS
# --------------------------------------------------

financial_tools = [
    get_transaction_summary,
    get_transaction_status,
    get_category_analysis,
    get_monthly_analysis,
    get_city_analysis,
    get_top_customers,
    get_top_merchants,
    get_high_value_transactions,
    analyze_fraud_transaction
]