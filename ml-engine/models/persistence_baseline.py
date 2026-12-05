
import pandas as pd
import numpy as np
from pathlib import Path

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT / "ml-engine" / "data" /
    "processed" / "bond_yield_features.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load processed dataset
df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])

# Actual next-month yield
y_actual = df["target_next_month_10y"]

# Persistence prediction:
# Next month's yield = Current month's 10-year yield
y_pred = df["Government bond yield, 10 years to maturity"]

# Same chronological 80:20 test split
split_index = int(len(df) * 0.80)

actual_test = y_actual.iloc[split_index:]
pred_test = y_pred.iloc[split_index:]

# Evaluation
mae = mean_absolute_error(actual_test, pred_test)
rmse = np.sqrt(mean_squared_error(actual_test, pred_test))
r2 = r2_score(actual_test, pred_test)

print("===== PERSISTENCE BASELINE PERFORMANCE =====")
print(f"MAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2 Score: {r2:.4f}")

# Prediction comparison
results = pd.DataFrame({
    "Date": df["date"].iloc[split_index:].values,
    "Actual_Yield": actual_test.values,
    "Predicted_Yield": pred_test.values
})

print("\n===== FIRST 10 PREDICTIONS =====")
print(results.head(10).to_string(index=False))

# Save predictions
results.to_csv(
    OUTPUT_DIR / "persistence_baseline_predictions.csv",
    index=False
)

print("\nPersistence baseline predictions saved successfully.")
