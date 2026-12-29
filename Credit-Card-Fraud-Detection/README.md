# Credit Card Fraud Detection

This fifth-semester machine learning project compares a baseline, Logistic
Regression, Random Forest, and XGBoost on simulated payment transactions. It
uses time-based train, validation, and test periods so the evaluation predicts
future transactions from past data.

- **Course:** Machine Learning (`AI-312`)
- **Program:** B.S. Artificial Intelligence, Semester 5, NFC Institute of Engineering and Technology (NFC-IET)

## Requirements

- Python 3.10–3.13
- Packages listed in `requirements.txt`

Create an environment and install the dependencies:

```bash
python -m venv .venv
```

Activate it with `source .venv/bin/activate` on macOS/Linux or
`.venv\Scripts\Activate.ps1` in Windows PowerShell, then run:

```bash
python -m pip install -r requirements.txt
```

## Run the project

To explore the data, train and tune the models, and review the results, start
the notebook from this directory and run all cells:

```bash
jupyter notebook fraud_detection.ipynb
```

To use the saved model on six sample transactions from the test period:

```bash
python predict.py
```

## Project files

| File | Description |
| --- | --- |
| `fraud_detection.ipynb` | Data exploration, time-based split, model training, tuning, evaluation, and sample predictions |
| `predict.py` | Loads the saved model and prints predictions for sample test transactions |
| `model/fraud_model.joblib` | Trained Random Forest model, selected features, and decision threshold |
| `data/transactions.csv.gz` | Compressed transaction dataset; pandas reads it directly |
| `Project_Report.pdf` / `Project_Report.docx` | Full project report |
| `VIVA_NOTES.md` | Notes for the project demonstration and viva |
| `requirements.txt` | Python dependencies |

## Dataset and results

The dataset contains 267,816 simulated transactions with 21 columns across
August 19 to September 29, 2018. Fewer than 1% of the transactions are marked
as fraud. The data and its feature descriptions are credited to the
[Fraud Detection Handbook transformed-data repository](https://github.com/Fraud-Detection-Handbook/simulated-data-transformed).
These are simulated records, not real cardholder transactions.

The final model was selected using validation F1. The table below shows the
reported test-period results:

| Model | Accuracy | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| Baseline (always normal) | 0.991 | 0.000 | 0.000 | 0.000 |
| Logistic Regression | 0.995 | 0.801 | 0.592 | 0.681 |
| XGBoost | 0.996 | 0.885 | 0.618 | 0.728 |
| **Random Forest (selected)** | **0.996** | **0.919** | **0.638** | **0.753** |

This is an educational project. Its results describe performance on the
simulated dataset and are not a claim of production or real-world
fraud-detection performance.

## Credits

- Dataset, feature descriptions, and the time-split approach: *Reproducible
  Machine Learning for Credit Card Fraud Detection – Practical Handbook* by
  Le Borgne, Siblini, Lebichot, and Bontempi. See the
  [handbook repository](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook).
- Individual project by Muawiya Amir (2k24_BSAI_72).
- The code, notebook text, README, and report were written with AI assistance
  from Claude (Anthropic).
