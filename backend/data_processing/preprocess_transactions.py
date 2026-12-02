import pandas as pd
import numpy as np

# ==========================================================
# 1. LOAD DATA
# ==========================================================

df = pd.read_csv("data/raw/financial_transactions.csv")

print("Original Dataset Shape:", df.shape)

# ==========================================================
# 2. REMOVE DUPLICATES
# ==========================================================

df.drop_duplicates(inplace=True)

df.drop_duplicates(
    subset=["transaction_id"],
    keep="first",
    inplace=True
)

# ==========================================================
# 3. HANDLE MISSING VALUES
# ==========================================================

df.dropna(subset=["transaction_id", "customer_id"], inplace=True)

df["amount"] = df["amount"].fillna(df["amount"].median())

df["category"] = df["category"].fillna("Unknown")
df["payment_method"] = df["payment_method"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")
df["device_type"] = df["device_type"].fillna("Unknown")
df["status"] = df["status"].fillna("Unknown")

# ==========================================================
# 4. DATA TYPE CONVERSION
# ==========================================================

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

df["amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)

df.dropna(subset=["transaction_date", "amount"], inplace=True)

# ==========================================================
# 5. FEATURE ENGINEERING
# ==========================================================

# Date-based features
df["year"] = df["transaction_date"].dt.year
df["month"] = df["transaction_date"].dt.month
df["day"] = df["transaction_date"].dt.day
df["day_of_week"] = df["transaction_date"].dt.dayofweek
df["weekend"] = df["day_of_week"].isin([5, 6]).astype(int)

# Amount-based features
df["high_value_transaction"] = (
    df["amount"] >= 25000
).astype(int)

# Transaction status features
df["is_successful"] = (
    df["status"] == "Successful"
).astype(int)

df["is_failed"] = (
    df["status"] == "Failed"
).astype(int)

# ==========================================================
# 6. DATA VALIDATION
# ==========================================================

print("\n========== VALIDATION ==========")

print("Processed Shape:", df.shape)
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())

# ==========================================================
# 7. SAVE PROCESSED DATA
# ==========================================================

output_path = "data/processed/processed_transactions.csv"

df.to_csv(output_path, index=False)

print("\nPreprocessing completed successfully!")
print("Processed dataset saved at:", output_path)