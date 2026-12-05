
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

OUTPUT_DIR = Path("ml-engine/outputs")

# Load V1 predictions
df = pd.read_csv(OUTPUT_DIR / "linear_regression_predictions.csv")

df.columns = [col.strip().lower() for col in df.columns]

df["date"] = pd.to_datetime(df["date"])

# Calculate prediction errors
df["error"] = df["actual_yield"] - df["predicted_yield"]
df["absolute_error"] = df["error"].abs()
df["squared_error"] = df["error"] ** 2

# Save detailed error analysis
df.to_csv(OUTPUT_DIR / "linear_regression_error_analysis.csv", index=False)

# Summary statistics
print("\nERROR ANALYSIS - LINEAR REGRESSION V1")
print("-------------------------------------")
print("Mean Error:", round(df["error"].mean(), 6))
print("Mean Absolute Error:", round(df["absolute_error"].mean(), 6))
print("Maximum Absolute Error:", round(df["absolute_error"].max(), 6))
print("Minimum Absolute Error:", round(df["absolute_error"].min(), 6))
print("Error Standard Deviation:", round(df["error"].std(), 6))

# Plot actual vs predicted yield
plt.figure(figsize=(12, 6))
plt.plot(df["date"], df["actual_yield"], label="Actual Yield")
plt.plot(df["date"], df["predicted_yield"], label="Predicted Yield")
plt.title("Actual vs Predicted 10-Year Government Bond Yield")
plt.xlabel("Date")
plt.ylabel("Yield (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "actual_vs_predicted_v1.png")
plt.close()

# Plot residuals over time
plt.figure(figsize=(12, 5))
plt.plot(df["date"], df["error"], label="Prediction Error")
plt.axhline(y=0, linestyle="--")
plt.title("Prediction Residuals Over Time")
plt.xlabel("Date")
plt.ylabel("Actual - Predicted Yield (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "residuals_over_time_v1.png")
plt.close()

# Residual distribution
plt.figure(figsize=(8, 5))
plt.hist(df["error"], bins=15, edgecolor="black")
plt.title("Distribution of Prediction Errors")
plt.xlabel("Prediction Error (%)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "residual_distribution_v1.png")
plt.close()

print("\nGenerated:")
print("- linear_regression_error_analysis.csv")
print("- actual_vs_predicted_v1.png")
print("- residuals_over_time_v1.png")
print("- residual_distribution_v1.png")
