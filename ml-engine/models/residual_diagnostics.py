
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.stats.stattools import durbin_watson

OUTPUT_DIR = Path("ml-engine/outputs")

df = pd.read_csv(
    OUTPUT_DIR / "linear_regression_error_analysis.csv"
)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

residuals = df["error"].dropna()

# 1. Durbin-Watson test
dw_stat = durbin_watson(residuals)

print("\nRESIDUAL AUTOCORRELATION ANALYSIS")
print("----------------------------------")
print("Durbin-Watson Statistic:", round(dw_stat, 4))

if dw_stat < 1.5:
    print("Interpretation: Possible positive autocorrelation.")
elif dw_stat > 2.5:
    print("Interpretation: Possible negative autocorrelation.")
else:
    print("Interpretation: No strong first-order autocorrelation signal.")

# 2. Ljung-Box test
ljung_box = acorr_ljungbox(
    residuals,
    lags=[6, 12],
    return_df=True
)

print("\nLJUNG-BOX TEST")
print(ljung_box.round(6))

# 3. Residual autocorrelation plot
plt.figure(figsize=(10, 5))
pd.plotting.autocorrelation_plot(residuals)
plt.title("Residual Autocorrelation - Linear Regression V1")
plt.xlabel("Lag")
plt.ylabel("Autocorrelation")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "residual_autocorrelation_v1.png"
)
plt.close()

# Save Ljung-Box results
ljung_box.to_csv(
    OUTPUT_DIR / "ljung_box_test_v1.csv"
)

print("\nGenerated:")
print("- residual_autocorrelation_v1.png")
print("- ljung_box_test_v1.csv")
