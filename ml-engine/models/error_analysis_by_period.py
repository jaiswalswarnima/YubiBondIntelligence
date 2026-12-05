
from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path("ml-engine/outputs")

# Load prediction errors
df = pd.read_csv(
    OUTPUT_DIR / "linear_regression_error_analysis.csv"
)

df["date"] = pd.to_datetime(df["date"])

# Group predictions by year
df["year"] = df["date"].dt.year

yearly_analysis = (
    df.groupby("year")
    .agg(
        observations=("error", "count"),
        mean_error=("error", "mean"),
        MAE=("absolute_error", "mean"),
        RMSE=("squared_error", lambda x: x.mean() ** 0.5),
        max_absolute_error=("absolute_error", "max")
    )
    .reset_index()
)

print("\nYEAR-WISE MODEL ERROR ANALYSIS")
print("--------------------------------")
print(yearly_analysis.round(6).to_string(index=False))

# Identify highest and lowest error years
best_year = yearly_analysis.loc[yearly_analysis["MAE"].idxmin()]
worst_year = yearly_analysis.loc[yearly_analysis["MAE"].idxmax()]

print("\nBEST PERFORMING YEAR:")
print(best_year.to_string())

print("\nWORST PERFORMING YEAR:")
print(worst_year.to_string())

# Save report
yearly_analysis.to_csv(
    OUTPUT_DIR / "yearly_error_analysis.csv",
    index=False
)

print("\nReport saved: yearly_error_analysis.csv")
