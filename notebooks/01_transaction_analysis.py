import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/raw/financial_transactions.csv")

# ==========================================================
# 1. BASIC OVERVIEW
# ==========================================================

print("\n========== DATASET OVERVIEW ==========")

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nDataset Info:")
df.info()

# ==========================================================
# 2. DATA QUALITY
# ==========================================================

print("\n========== DATA QUALITY ==========")

print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nDuplicate Transaction IDs:",
      df["transaction_id"].duplicated().sum())

# ==========================================================
# 3. STATISTICAL ANALYSIS
# ==========================================================

print("\n========== STATISTICAL ANALYSIS ==========")

print("\nAmount Statistics:\n", df["amount"].describe())

print("\nTotal Transaction Amount:", df["amount"].sum())
print("Average Transaction Amount:", df["amount"].mean())
print("Median Transaction Amount:", df["amount"].median())
print("Maximum Transaction Amount:", df["amount"].max())
print("Minimum Transaction Amount:", df["amount"].min())

# ==========================================================
# 4. CATEGORY ANALYSIS
# ==========================================================

print("\n========== CATEGORY ANALYSIS ==========")

print("\nTransaction Count by Category:")
print(df["category"].value_counts())

print("\nTotal Amount by Category:")
print(df.groupby("category")["amount"].sum().sort_values(ascending=False))

print("\nAverage Amount by Category:")
print(df.groupby("category")["amount"].mean().sort_values(ascending=False))

# ==========================================================
# 5. PAYMENT METHOD ANALYSIS
# ==========================================================

print("\n========== PAYMENT METHOD ANALYSIS ==========")

print("\nTransaction Count:")
print(df["payment_method"].value_counts())

print("\nAmount by Payment Method:")
print(df.groupby("payment_method")["amount"].sum().sort_values(ascending=False))

# ==========================================================
# 6. TRANSACTION STATUS ANALYSIS
# ==========================================================

print("\n========== STATUS ANALYSIS ==========")

print("\nTransaction Status Counts:")
print(df["status"].value_counts())

print("\nStatus Percentage:")
print(df["status"].value_counts(normalize=True) * 100)

print("\nAmount by Status:")
print(df.groupby("status")["amount"].sum())

# ==========================================================
# 7. DEBIT VS CREDIT ANALYSIS
# ==========================================================

print("\n========== DEBIT VS CREDIT ==========")

print("\nTransaction Count:")
print(df["transaction_type"].value_counts())

print("\nTotal Amount:")
print(df.groupby("transaction_type")["amount"].sum())

print("\nAverage Amount:")
print(df.groupby("transaction_type")["amount"].mean())

# ==========================================================
# 8. CITY ANALYSIS
# ==========================================================

print("\n========== CITY ANALYSIS ==========")

print("\nTransaction Count by City:")
print(df["city"].value_counts())

print("\nAmount by City:")
print(df.groupby("city")["amount"].sum().sort_values(ascending=False))

# ==========================================================
# 9. CUSTOMER ANALYSIS
# ==========================================================

print("\n========== CUSTOMER ANALYSIS ==========")

customer_transactions = df.groupby("customer_id").agg(
    transaction_count=("transaction_id", "count"),
    total_amount=("amount", "sum"),
    average_amount=("amount", "mean")
)

print("\nTop 10 Customers by Transaction Amount:")
print(customer_transactions.sort_values("total_amount", ascending=False).head(10))

print("\nTop 10 Customers by Transaction Count:")
print(customer_transactions.sort_values("transaction_count", ascending=False).head(10))

# ==========================================================
# 10. MERCHANT ANALYSIS
# ==========================================================

print("\n========== MERCHANT ANALYSIS ==========")

print("\nTop 10 Merchants by Transaction Amount:")
print(df.groupby("merchant")["amount"].sum().sort_values(ascending=False).head(10))

print("\nTop 10 Merchants by Transaction Count:")
print(df["merchant"].value_counts().head(10))

# ==========================================================
# 11. DEVICE ANALYSIS
# ==========================================================

print("\n========== DEVICE ANALYSIS ==========")

print("\nTransaction Count by Device:")
print(df["device_type"].value_counts())

print("\nAmount by Device:")
print(df.groupby("device_type")["amount"].sum())

# ==========================================================
# 12. DATE-BASED ANALYSIS
# ==========================================================

print("\n========== DATE ANALYSIS ==========")

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

df["month"] = df["transaction_date"].dt.month
df["day_of_week"] = df["transaction_date"].dt.day_name()

print("\nTransactions by Month:")
print(df.groupby("month")["transaction_id"].count())

print("\nAmount by Month:")
print(df.groupby("month")["amount"].sum())

print("\nTransactions by Day of Week:")
print(df["day_of_week"].value_counts())

# ==========================================================
# 13. CORRELATION ANALYSIS
# ==========================================================

print("\n========== CORRELATION ANALYSIS ==========")

numeric_df = df.select_dtypes(include=np.number)

print("\nCorrelation Matrix:")
print(numeric_df.corr())

# ==========================================================
# 14. VISUALIZATIONS
# ==========================================================

print("\n========== GENERATING VISUALIZATIONS ==========")

# Transaction Amount Distribution
plt.figure(figsize=(10, 5))
sns.histplot(df["amount"], bins=50, kde=True)
plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Category-wise Transaction Amount
category_amounts = df.groupby("category")["amount"].sum().sort_values()

plt.figure(figsize=(10, 6))
category_amounts.plot(kind="barh")
plt.title("Total Transaction Amount by Category")
plt.xlabel("Total Amount")
plt.tight_layout()
plt.show()

# Payment Method Distribution
plt.figure(figsize=(8, 5))
df["payment_method"].value_counts().plot(kind="bar")
plt.title("Transactions by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Transaction Status Distribution
plt.figure(figsize=(7, 5))
df["status"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Transaction Status Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()

# Debit vs Credit
plt.figure(figsize=(7, 5))
df.groupby("transaction_type")["amount"].sum().plot(kind="bar")
plt.title("Debit vs Credit Transaction Amount")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.show()

# City-wise Transaction Amount
city_amounts = df.groupby("city")["amount"].sum().sort_values()

plt.figure(figsize=(10, 6))
city_amounts.plot(kind="barh")
plt.title("Total Transaction Amount by City")
plt.xlabel("Total Amount")
plt.tight_layout()
plt.show()

# Monthly Transaction Trends
monthly_amounts = df.groupby("month")["amount"].sum()

plt.figure(figsize=(10, 5))
monthly_amounts.plot(kind="line", marker="o")
plt.title("Monthly Transaction Amount Trend")
plt.xlabel("Month")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.show()

# Device Distribution
plt.figure(figsize=(7, 5))
df["device_type"].value_counts().plot(kind="bar")
plt.title("Transactions by Device Type")
plt.xlabel("Device")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

print("\nEDA COMPLETED SUCCESSFULLY!")