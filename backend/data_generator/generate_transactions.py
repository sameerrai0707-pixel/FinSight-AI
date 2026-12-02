import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Dataset configuration
NUM_TRANSACTIONS = 10000
NUM_CUSTOMERS = 1000

# Transaction categories
categories = [
    "Groceries",
    "Shopping",
    "Travel",
    "Food",
    "Entertainment",
    "Healthcare",
    "Utilities",
    "Education",
    "Fuel",
    "Rent"
]

# Payment methods
payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
    "Cash"
]

# Transaction types
transaction_types = [
    "Debit",
    "Credit"
]

# Transaction statuses
statuses = [
    "Successful",
    "Failed",
    "Pending"
]

# Cities
cities = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Pune",
    "Hyderabad",
    "Chennai",
    "Kolkata",
    "Ahmedabad",
    "Jaipur",
    "Lucknow"
]

# Device types
device_types = [
    "Mobile",
    "Desktop",
    "Tablet"
]


def generate_transaction(transaction_id):
    customer_id = f"CUST{random.randint(1, NUM_CUSTOMERS):04d}"

    transaction_date = datetime.now() - timedelta(
        days=random.randint(0, 365)
    )

    transaction_time = transaction_date.strftime("%H:%M:%S")
    transaction_date = transaction_date.strftime("%Y-%m-%d")

    transaction_type = random.choice(transaction_types)
    category = random.choice(categories)
    amount = round(random.uniform(100, 50000), 2)
    payment_method = random.choice(payment_methods)
    city = random.choice(cities)
    device_type = random.choice(device_types)
    status = random.choices(
        statuses,
        weights=[90, 5, 5]
    )[0]

    merchant = f"Merchant_{random.randint(1, 500)}"

    return {
        "transaction_id": transaction_id,
        "customer_id": customer_id,
        "transaction_date": transaction_date,
        "transaction_time": transaction_time,
        "transaction_type": transaction_type,
        "category": category,
        "amount": amount,
        "payment_method": payment_method,
        "merchant": merchant,
        "city": city,
        "device_type": device_type,
        "status": status
    }


# Generate all transactions
transactions = []

for i in range(NUM_TRANSACTIONS):
    transaction_id = f"TXN{i + 100001}"
    transaction = generate_transaction(transaction_id)
    transactions.append(transaction)

# Convert transactions into a DataFrame
df = pd.DataFrame(transactions)


# Save dataset
output_path = "data/raw/financial_transactions.csv"
df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print(f"Total transactions: {len(df)}")
print(f"Dataset saved at: {output_path}")

# Display sample data
print("\nFirst 5 transactions:")
print(df.head())

print("\nDataset information:")
print(df.info())