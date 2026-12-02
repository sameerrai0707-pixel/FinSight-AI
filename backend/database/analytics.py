import sqlite3
import pandas as pd

DB_PATH = "data/fin_sight.db"


def execute_query(query):
    conn = sqlite3.connect(DB_PATH)

    result = pd.read_sql_query(query, conn)

    conn.close()

    return result


# ==========================================================
# 1. FINANCIAL SUMMARY
# ==========================================================

def financial_summary():

    query = """
    SELECT
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_transaction_amount,
        AVG(amount) AS average_transaction_amount,
        MAX(amount) AS highest_transaction,
        MIN(amount) AS lowest_transaction
    FROM transactions;
    """

    return execute_query(query)


# ==========================================================
# 2. TRANSACTION STATUS
# ==========================================================

def transaction_status_analysis():

    query = """
    SELECT
        status,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY status
    ORDER BY transaction_count DESC;
    """

    return execute_query(query)


# ==========================================================
# 3. CATEGORY ANALYSIS
# ==========================================================

def category_analysis():

    query = """
    SELECT
        category,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_amount
    FROM transactions
    GROUP BY category
    ORDER BY total_amount DESC;
    """

    return execute_query(query)


# ==========================================================
# 4. PAYMENT METHOD ANALYSIS
# ==========================================================

def payment_analysis():

    query = """
    SELECT
        payment_method,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY payment_method
    ORDER BY total_amount DESC;
    """

    return execute_query(query)


# ==========================================================
# 5. CITY ANALYSIS
# ==========================================================

def city_analysis():

    query = """
    SELECT
        city,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY city
    ORDER BY total_amount DESC;
    """

    return execute_query(query)


# ==========================================================
# 6. DEBIT VS CREDIT
# ==========================================================

def debit_credit_analysis():

    query = """
    SELECT
        transaction_type,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_amount
    FROM transactions
    GROUP BY transaction_type;
    """

    return execute_query(query)


# ==========================================================
# 7. MONTHLY ANALYSIS
# ==========================================================

def monthly_analysis():

    query = """
    SELECT
        strftime('%Y-%m', transaction_date) AS month,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY month
    ORDER BY month;
    """

    return execute_query(query)


# ==========================================================
# 8. TOP CUSTOMERS
# ==========================================================

def top_customers(limit=10):

    query = f"""
    SELECT
        customer_id,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount,
        AVG(amount) AS average_amount
    FROM transactions
    GROUP BY customer_id
    ORDER BY total_amount DESC
    LIMIT {int(limit)};
    """

    return execute_query(query)


# ==========================================================
# 9. TOP MERCHANTS
# ==========================================================

def top_merchants(limit=10):

    query = f"""
    SELECT
        merchant,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY merchant
    ORDER BY total_amount DESC
    LIMIT {int(limit)};
    """

    return execute_query(query)


# ==========================================================
# 10. DEVICE ANALYSIS
# ==========================================================

def device_analysis():

    query = """
    SELECT
        device_type,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_amount
    FROM transactions
    GROUP BY device_type
    ORDER BY transaction_count DESC;
    """

    return execute_query(query)


# ==========================================================
# 11. FAILED TRANSACTION ANALYSIS
# ==========================================================

def failed_transaction_analysis():

    query = """
    SELECT
        COUNT(*) AS failed_transactions,
        SUM(amount) AS failed_transaction_amount
    FROM transactions
    WHERE status = 'Failed';
    """

    return execute_query(query)


# ==========================================================
# 12. HIGH VALUE TRANSACTIONS
# ==========================================================

def high_value_transactions(threshold=25000):

    query = """
    SELECT *
    FROM transactions
    WHERE amount >= ?
    ORDER BY amount DESC;
    """

    conn = sqlite3.connect(DB_PATH)

    result = pd.read_sql_query(
        query,
        conn,
        params=(threshold,)
    )

    conn.close()

    return result


# ==========================================================
# 13. TEST ANALYTICS ENGINE
# ==========================================================

if __name__ == "__main__":

    print("\n========== FINANCIAL SUMMARY ==========")
    print(financial_summary())

    print("\n========== TRANSACTION STATUS ==========")
    print(transaction_status_analysis())

    print("\n========== CATEGORY ANALYSIS ==========")
    print(category_analysis())

    print("\n========== PAYMENT ANALYSIS ==========")
    print(payment_analysis())

    print("\n========== CITY ANALYSIS ==========")
    print(city_analysis())

    print("\n========== DEBIT VS CREDIT ==========")
    print(debit_credit_analysis())

    print("\n========== MONTHLY ANALYSIS ==========")
    print(monthly_analysis())

    print("\n========== TOP CUSTOMERS ==========")
    print(top_customers())

    print("\n========== TOP MERCHANTS ==========")
    print(top_merchants())

    print("\n========== DEVICE ANALYSIS ==========")
    print(device_analysis())

    print("\n========== FAILED TRANSACTIONS ==========")
    print(failed_transaction_analysis())

    print("\n========== HIGH VALUE TRANSACTIONS ==========")
    print(high_value_transactions().head(10))