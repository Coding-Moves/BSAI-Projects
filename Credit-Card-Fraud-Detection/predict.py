"""Use the saved model without training. Run: python predict.py"""
from pathlib import Path

import joblib
import pandas as pd

HERE = Path(__file__).parent
saved = joblib.load(HERE / "model" / "fraud_model.joblib")
data = pd.read_csv(HERE / "data" / "transactions.csv.gz", parse_dates=["TX_DATETIME"])

# Test period only: the model did not train on these rows.
test = data[data["TX_DATETIME"] >= "2018-09-23"]
rows = pd.concat([test[test["TX_FRAUD"] == 1].sample(3, random_state=7),
                  test[test["TX_FRAUD"] == 0].sample(3, random_state=7)])
probability = saved["model"].predict_proba(rows[saved["features"]])[:, 1]

print("Model:", saved["name"])
for (_, row), p in zip(rows.iterrows(), probability):
    answer = "FRAUD " if p >= saved["threshold"] else "normal"
    truth = "FRAUD" if row["TX_FRAUD"] == 1 else "normal"
    print(f"Amount {row['TX_AMOUNT']:8.2f} | fraud chance {p:6.1%} | model: {answer} | truth: {truth}")
