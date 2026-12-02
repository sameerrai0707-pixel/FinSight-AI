import pandas as pd
import sqlite3

# ==========================================================
# 1. LOAD PROCESSED DATA
# ==========================================================

df = pd.read_csv("data/processed/processed_transactions.csv")

# ==========================================================
# 2. CREATE DATABASE CONNECTION
# ==========================================================

conn = sqlite3.connect("data/fin_sight.db")

# ==========================================================
# 3. LOAD DATA INTO DATABASE
# ==========================================================

df.to_sql(
    "transactions",
    conn,
    if_exists="replace",
    index=False
)

# ==========================================================
# 4. VERIFY DATABASE
# ==========================================================

query = "SELECT COUNT(*) FROM transactions"

result = pd.read_sql_query(query, conn)

print("Transactions Loaded:", result.iloc[0, 0])

# ==========================================================
# 5. CLOSE CONNECTION
# ==========================================================

conn.close()

print("\nDatabase created and loaded successfully!")