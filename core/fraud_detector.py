# Fraud burst detection
# core/fraud_detector.py

import pandas as pd

def detect_fraud(df):
    """
    Detect burst fraud:
    High-value transactions from same account in short time.
    """
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values(['account_id', 'timestamp'])

    fraud_accounts = []

    for account, group in df.groupby("account_id"):
        group = group.reset_index(drop=True)

        for i in range(len(group) - 5):
            window = group.iloc[i:i+5]
            time_diff = (window.iloc[-1]["timestamp"] - window.iloc[0]["timestamp"]).seconds
            
            if time_diff < 60 and window["amount"].mean() > 20000:
                fraud_accounts.append(account)
                break

    return fraud_accounts