
import pandas as pd
import numpy as np
from pathlib import Path

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "outputs"

# Load prediction files
persistence = pd.read_csv(
    OUTPUT_DIR / "persistence_baseline_predictions.csv"
)

linear = pd.read_csv(
    OUTPUT_DIR / "linear_regression_predictions.csv"
)

random_forest = pd.read_csv(
    OUTPUT_DIR / "random_forest_predictions.csv"
)

# Verify dates and actual values match
assert persistence["Date"].equals(linear["Date"])
assert persistence["Date"].equals(random_forest["Date"])

assert np.allclose(persistence["Actual_Yield"], linear["Actual_Yield"])
assert np.allclose(persistence["Actual_Yield"], random_forest["Actual_Yield"])

y_actual = persistence["Actual_Yield"]

# Model predictions
predictions = {
    "Persistence Baseline": persistence["Predicted_Yield"],
    "Linear Regression": linear["Predicted_Yield"],
    "Random Forest": random_forest["Predicted_Yield"]
}

# Calculate evaluation metrics
records = []

for model_name, y_pred in predictions.items():

    mae = mean_absolute_error(y_actual, y_pred)
    rmse = np.sqrt(mean_squared_error(y_actual, y_pred))
    r2 = r2_score(y_actual, y_pred)

    records.append({
        "Model": model_name,
        "MAE": mae,
        "RMSE": rmse,
        "R2_Score": r2
    })

# Create evaluation report
report = pd.DataFrame(records)

# Identify best model by each metric
print("===== FINAL MODEL EVALUATION =====")
print(report.to_string(index=False))

print("\n===== BEST MODEL BY METRIC =====")
print("Lowest MAE:", report.loc[report["MAE"].idxmin(), "Model"])
print("Lowest RMSE:", report.loc[report["RMSE"].idxmin(), "Model"])
print("Highest R2:", report.loc[report["R2_Score"].idxmax(), "Model"])

# Save final report
report.to_csv(
    OUTPUT_DIR / "final_model_evaluation.csv",
    index=False
)

print("\nFinal evaluation report saved successfully.")
