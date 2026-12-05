
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "india_gsec_yield_curve.csv"
OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])

yield_cols = [
    col for col in df.columns
    if col.startswith("Government bond yield")
]

print("===== DATASET OVERVIEW =====")
print("Shape:", df.shape)
print("Date range:", df["date"].min(), "to", df["date"].max())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum().to_string())

print("\n===== 10 YEAR YIELD SUMMARY =====")
ten_year_col = "Government bond yield, 10 years to maturity"
print(df[ten_year_col].describe())

# 1. 10-year yield trend
plt.figure(figsize=(12, 5))
plt.plot(df["date"], df[ten_year_col])
plt.title("India Government 10-Year Bond Yield Trend")
plt.xlabel("Date")
plt.ylabel("Yield (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "10_year_yield_trend.png")
plt.close()

# 2. Latest available yield curve
latest = df.dropna(subset=yield_cols[:10]).iloc[-1]
maturities = list(range(1, 11))
latest_yields = [
    latest[f"Government bond yield, {i} year{'s' if i > 1 else ''} to maturity"]
    for i in maturities
]

plt.figure(figsize=(10, 5))
plt.plot(maturities, latest_yields, marker="o")
plt.title("Latest Government Bond Yield Curve (1–10 Years)")
plt.xlabel("Maturity (Years)")
plt.ylabel("Yield (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "yield_curve.png")
plt.close()

# 3. Missing values
missing = df[yield_cols].isnull().sum()
missing = missing[missing > 0]

plt.figure(figsize=(12, 5))
missing.sort_values().plot(kind="bar")
plt.title("Missing Values by Bond Maturity")
plt.xlabel("Maturity")
plt.ylabel("Missing Observations")
plt.xticks(rotation=75)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "missing_values.png")
plt.close()

# 4. Yield correlation
correlation_data = df[yield_cols[:10]].dropna()
plt.figure(figsize=(10, 8))
sns.heatmap(
    correlation_data.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Government Bond Yield Correlation (1–10 Years)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "yield_correlation.png")
plt.close()

print("\n===== EDA COMPLETED SUCCESSFULLY =====")
print("Generated visualizations:")
print("1. 10_year_yield_trend.png")
print("2. yield_curve.png")
print("3. missing_values.png")
print("4. yield_correlation.png")
print("\nOutput folder:", OUTPUT_DIR)
