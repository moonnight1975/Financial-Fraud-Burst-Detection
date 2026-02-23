# Creates synthetic transaction CSV
# generate_data.py

import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Create data folder if not exists
if not os.path.exists("data"):
    os.makedirs("data")

num_transactions = 1000
accounts = [f"A{random.randint(100,999)}" for _ in range(60)]
locations = ["Mumbai", "Delhi", "Bangalore", "Chennai"]

data = []
start_time = datetime.now()

# Normal Transactions
for i in range(num_transactions - 30):
    transaction = {
        "transaction_id": f"T{i+1}",
        "account_id": random.choice(accounts),
        "amount": random.randint(100, 15000),
        "timestamp": start_time + timedelta(seconds=i * 20),
        "location": random.choice(locations)
    }
    data.append(transaction)

# Inject Fraud Burst
fraud_account = random.choice(accounts)
burst_start_time = start_time + timedelta(minutes=50)

for i in range(30):
    transaction = {
        "transaction_id": f"F{i+1}",
        "account_id": fraud_account,
        "amount": random.randint(25000, 50000),  # High value
        "timestamp": burst_start_time + timedelta(seconds=i * 5),
        "location": random.choice(locations)
    }
    data.append(transaction)

# Create DataFrame
df = pd.DataFrame(data)
df = df.sort_values("timestamp")

# Save inside data folder
df.to_csv("data/transactions.csv", index=False)

print("✅ transactions.csv created inside data/ folder")
print(f"🚨 Fraud burst injected in account: {fraud_account}")