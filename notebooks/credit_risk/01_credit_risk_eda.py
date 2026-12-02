import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================================
# 1. LOAD DATA
# ==========================================================

df = pd.read_csv("data/raw/credit_risk_dataset.csv")

print("\n========== DATASET OVERVIEW ==========")

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:")
print(df.dtypes)

# ==========================================================
# 2. DATA QUALITY
# ==========================================================

print("\n========== DATA QUALITY ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# ==========================================================
# 3. STATISTICAL ANALYSIS
# ==========================================================

print("\n========== STATISTICS ==========")

print(df.describe(include="all"))

# ==========================================================
# 4. TARGET ANALYSIS
# ==========================================================

print("\n========== TARGET ANALYSIS ==========")

print("\nTarget Distribution:")
print(df["loan_status"].value_counts())

print("\nTarget Percentage:")
print(df["loan_status"].value_counts(normalize=True) * 100)

# ==========================================================
# 5. NUMERICAL FEATURE ANALYSIS
# ==========================================================

numerical_columns = df.select_dtypes(include=np.number).columns

print("\n========== NUMERICAL FEATURES ==========")

print("\nCorrelation Matrix:")
print(df[numerical_columns].corr())

# ==========================================================
# 6. CATEGORICAL FEATURE ANALYSIS
# ==========================================================

categorical_columns = df.select_dtypes(include="object").columns

print("\n========== CATEGORICAL FEATURES ==========")

for column in categorical_columns:
    print(f"\n{column}:")
    print(df[column].value_counts())

# ==========================================================
# 7. VISUALIZATIONS
# ==========================================================

# Target Distribution
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="loan_status")
plt.title("Loan Default Distribution")
plt.tight_layout()
plt.show()

# Loan Amount Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="loan_amnt", bins=40, kde=True)
plt.title("Loan Amount Distribution")
plt.tight_layout()
plt.show()

# Income Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="person_income", bins=40, kde=True)
plt.title("Income Distribution")
plt.tight_layout()
plt.show()

# Interest Rate Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="loan_int_rate", bins=40, kde=True)
plt.title("Interest Rate Distribution")
plt.tight_layout()
plt.show()

# Default rate by loan intent
plt.figure(figsize=(10, 5))
default_by_intent = df.groupby("loan_intent")["loan_status"].mean().sort_values()
default_by_intent.plot(kind="bar")
plt.title("Default Rate by Loan Intent")
plt.ylabel("Default Rate")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Default rate by home ownership
plt.figure(figsize=(8, 5))
default_by_home = df.groupby("person_home_ownership")["loan_status"].mean().sort_values()
default_by_home.plot(kind="bar")
plt.title("Default Rate by Home Ownership")
plt.ylabel("Default Rate")
plt.tight_layout()
plt.show()

# Correlation Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(
    df[numerical_columns].corr(),
    annot=True,
    fmt=".2f",
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

print("\nCredit Risk EDA Completed!")