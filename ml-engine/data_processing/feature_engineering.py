
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "data" / "india_gsec_yield_curve.csv"

OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "bond_yield_features.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Sort data chronologically
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

# Select 1-year to 10-year government bond yields
yield_cols = [
    f"Government bond yield, {i} year{'s' if i > 1 else ''} to maturity"
    for i in range(1, 11)
]

ten_year = "Government bond yield, 10 years to maturity"

# Target: next month's 10-year yield
df["target_next_month_10y"] = df[ten_year].shift(-1)

# Lag features
df["yield_lag_1"] = df[ten_year].shift(1)
df["yield_lag_2"] = df[ten_year].shift(2)
df["yield_lag_3"] = df[ten_year].shift(3)

# Rolling statistical features
df["rolling_mean_3"] = df[ten_year].rolling(window=3).mean()
df["rolling_std_3"] = df[ten_year].rolling(window=3).std()

# Feature selection
feature_cols = yield_cols + [
    "yield_lag_1",
    "yield_lag_2",
    "yield_lag_3",
    "rolling_mean_3",
    "rolling_std_3"
]

# Create final model dataset
model_df = df[
    ["date"] + feature_cols + ["target_next_month_10y"]
].copy()

# Remove rows with missing values
model_df = model_df.dropna().reset_index(drop=True)

# Save processed dataset
model_df.to_csv(OUTPUT_PATH, index=False)

# Summary
print("===== FEATURE ENGINEERING SUMMARY =====")
print("Original rows:", len(df))
print("Processed rows:", len(model_df))
print("Number of features:", len(feature_cols))

print("\nFeatures:")
for col in feature_cols:
    print("-", col)

print("\nTarget: target_next_month_10y")

print("\nDataset preview:")
print(model_df.head().to_string())

print("\nSaved successfully at:")
print(OUTPUT_PATH)
