import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================
# 1. PATHS
# ============================================================

DATA_PATH = "data/raw/creditcard.csv"
REPORT_DIR = "reports/fraud_detection"

os.makedirs(REPORT_DIR, exist_ok=True)

# ============================================================
# 2. LOAD DATA
# ============================================================

df = pd.read_csv(DATA_PATH)

print("\nDATASET SHAPE")
print(df.shape)

print("\nDATASET INFO")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATES")
print(df.duplicated().sum())

print("\nSTATISTICS")
print(df.describe())

# ============================================================
# 3. CLASS DISTRIBUTION
# ============================================================

print("\nCLASS DISTRIBUTION")
print(df["Class"].value_counts())

print("\nCLASS DISTRIBUTION PERCENTAGE")
print(df["Class"].value_counts(normalize=True) * 100)

plt.figure(figsize=(8, 6))

sns.countplot(data=df, x="Class")

plt.title("Fraud vs Legitimate Transactions")
plt.xlabel("Class")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/class_distribution.png",
    dpi=300
)

plt.close()

# ============================================================
# 4. FRAUD VS LEGITIMATE TRANSACTION AMOUNT
# ============================================================

plt.figure(figsize=(8, 6))

sns.boxplot(
    data=df,
    x="Class",
    y="Amount"
)

plt.title("Transaction Amount Distribution by Class")

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/amount_distribution.png",
    dpi=300
)

plt.close()

# ============================================================
# 5. LOG AMOUNT DISTRIBUTION
# ============================================================

df["Log_Amount"] = np.log1p(df["Amount"])

plt.figure(figsize=(8, 6))

sns.histplot(
    data=df,
    x="Log_Amount",
    hue="Class",
    bins=50,
    element="step"
)

plt.title("Log Transaction Amount Distribution")

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/log_amount_distribution.png",
    dpi=300
)

plt.close()

# ============================================================
# 6. TIME DISTRIBUTION
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Time",
    hue="Class",
    bins=50
)

plt.title("Transaction Time Distribution")

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/time_distribution.png",
    dpi=300
)

plt.close()

# ============================================================
# 7. CORRELATION
# ============================================================

correlation = df.corr(numeric_only=True)

plt.figure(figsize=(16, 12))

sns.heatmap(
    correlation,
    cmap="coolwarm",
    center=0
)

plt.title("Fraud Dataset Correlation")

plt.tight_layout()

plt.savefig(
    f"{REPORT_DIR}/correlation.png",
    dpi=300
)

plt.close()

# ============================================================
# 8. CLASS-WISE STATISTICS
# ============================================================

class_stats = df.groupby("Class").agg(
    transaction_count=("Class", "count"),
    average_amount=("Amount", "mean"),
    median_amount=("Amount", "median"),
    max_amount=("Amount", "max")
)

class_stats.to_csv(
    f"{REPORT_DIR}/class_statistics.csv"
)

# ============================================================
# 9. FRAUD AMOUNT ANALYSIS
# ============================================================

fraud_transactions = df[df["Class"] == 1]

print("\nFRAUD TRANSACTION STATISTICS")
print(fraud_transactions["Amount"].describe())

# ============================================================
# 10. SAVE SUMMARY
# ============================================================

summary = {
    "total_transactions": len(df),
    "fraud_transactions": int(df["Class"].sum()),
    "legitimate_transactions": int((df["Class"] == 0).sum()),
    "fraud_percentage": float(df["Class"].mean() * 100),
    "total_missing_values": int(df.isnull().sum().sum()),
    "duplicate_rows": int(df.duplicated().sum())
}

pd.DataFrame([summary]).to_csv(
    f"{REPORT_DIR}/dataset_summary.csv",
    index=False
)

print("\nEDA COMPLETED!")
print(f"Reports saved inside: {REPORT_DIR}")