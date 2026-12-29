# Viva notes (for you, do not submit)

**What does the project do?** It predicts if a card payment is fraud or normal. That is binary classification.

**Why not use accuracy?** Only about 0.9% is fraud. Saying "normal" every time gives 99.1% accuracy and catches nothing.

**Precision?** Of all alarms, how many were real fraud: 0.92. **Recall?** Of all frauds, how many we caught: 0.64. **F1?** One number that balances both: 0.75.

**Why split by time?** We predict the future from the past. A random split would let the model see the future.

**Why the empty week?** A bank confirms a fraud some days later, so the newest labels are not known yet.

**What is the validation set for?** Choosing settings, threshold and the final model. The test set is used once, at the end.

**What is the threshold?** The model gives a probability. At 0.41 or more we say fraud. 0.41 gave the best F1 on validation.

**Random Forest?** Many decision trees, each trained on a random sample of the data. They vote.

**XGBoost?** Trees built one after another. Each new tree fixes earlier mistakes.

**Is it overfitting?** Yes, partly. Training F1 is 1.00 and test F1 is 0.75. But validation (0.76) and test (0.75) are close, so it still works on new data.

**What is data leakage, and how did you avoid it?** Using information you would not have in real life. The scaler learns from training data only, and `TX_FRAUD_SCENARIO` is not an input because it gives away the answer.

**What does TERMINAL_ID_RISK_7DAY_WINDOW mean?** The share of fraud at that terminal over a 7-day window in the past. The window stops a week before the payment, because of the confirmation delay.

**Which frauds does it miss?** Stolen cards (57% caught) and hacked terminals (63% caught). Frauds above 220 are all caught.

**How would you improve it?** More training weeks, more customer features, and regular retraining.
