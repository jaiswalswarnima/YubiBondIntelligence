
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load predictions from both models
lr_path = OUTPUT_DIR / "linear_regression_predictions.csv"
rf_path = OUTPUT_DIR / "random_forest_predictions.csv"

lr = pd.read_csv(lr_path)
rf = pd.read_csv(rf_path)

# Compare actual values and predictions
comparison = pd.DataFrame({
    "Date": lr["Date"],
    "Actual_Yield": lr["Actual_Yield"],
    "Linear_Regression": lr["Predicted_Yield"],
    "Random_Forest": rf["Predicted_Yield"]
})

# Calculate absolute errors
comparison["LR_Absolute_Error"] = (
    comparison["Actual_Yield"] - comparison["Linear_Regression"]
).abs()

comparison["RF_Absolute_Error"] = (
    comparison["Actual_Yield"] - comparison["Random_Forest"]
).abs()

# Generate model summary
summary = pd.DataFrame({
    "Model": ["Linear Regression", "Random Forest"],
    "MAE": [
        comparison["LR_Absolute_Error"].mean(),
        comparison["RF_Absolute_Error"].mean()
    ]
})

print("===== MODEL COMPARISON REPORT =====")
print(summary.to_string(index=False))

print("\n===== FIRST 10 PREDICTIONS =====")
print(comparison.head(10).to_string(index=False))

# Save reports
comparison.to_csv(
    OUTPUT_DIR / "model_comparison_predictions.csv",
    index=False
)

summary.to_csv(
    OUTPUT_DIR / "model_comparison_summary.csv",
    index=False
)

print("\nComparison reports saved successfully.")
