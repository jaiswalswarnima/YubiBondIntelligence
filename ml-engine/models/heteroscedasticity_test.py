
from pathlib import Path
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan

OUTPUT_DIR = Path("ml-engine/outputs")

df = pd.read_csv(
    OUTPUT_DIR / "linear_regression_predictions.csv"
)

df.columns = df.columns.str.strip().str.lower()

# Calculate residuals
residuals = df["actual_yield"] - df["predicted_yield"]

# Use fitted values as a single explanatory variable
fitted_values = df["predicted_yield"]

# Auxiliary regression design matrix
X = sm.add_constant(fitted_values)

# Breusch-Pagan / Koenker test
lm_stat, lm_pvalue, f_stat, f_pvalue = het_breuschpagan(
    residuals,
    X
)

print("\nCORRECTED BREUSCH-PAGAN TEST")
print("----------------------------")
print("LM Statistic:", round(lm_stat, 6))
print("LM P-value:", round(lm_pvalue, 6))
print("F Statistic:", round(f_stat, 6))
print("F P-value:", round(f_pvalue, 6))

if lm_pvalue < 0.05:
    print("\nEvidence of heteroscedasticity detected.")
else:
    print("\nNo significant evidence of heteroscedasticity detected.")

print("\nNote: This tests whether residual variance changes")
print("with fitted yield values, not with every individual feature.")
