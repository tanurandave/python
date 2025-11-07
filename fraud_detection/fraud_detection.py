import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest


def generate_synthetic(n=1000, fraud_ratio=0.02, random_state=42):
    rng = np.random.RandomState(random_state)
    # Normal transactions: amount around 50 with small noise
    amounts = rng.normal(loc=50, scale=10, size=n)
    times = rng.randint(0, 24, size=n)
    # inject some fraudulent points: very large amounts
    num_fraud = max(1, int(n * fraud_ratio))
    fraud_idx = rng.choice(n, num_fraud, replace=False)
    amounts[fraud_idx] = rng.uniform(500, 2000, size=num_fraud)
    df = pd.DataFrame({'amount': amounts, 'hour': times})
    df['is_fraud'] = 0
    df.loc[fraud_idx, 'is_fraud'] = 1
    return df


def detect_anomalies(df):
    model = IsolationForest(contamination=0.02, random_state=42)
    X = df[['amount', 'hour']]
    model.fit(X)
    preds = model.predict(X)  # -1 for anomaly, 1 for normal
    df = df.copy()
    df['anomaly'] = (preds == -1).astype(int)
    return df, model


def main():
    df = generate_synthetic()
    df_detected, model = detect_anomalies(df)
    detected = df_detected[df_detected['anomaly'] == 1]
    print('Detected anomalies:')
    print(detected.sort_values('amount', ascending=False).head(20))

if __name__ == '__main__':
    main()
