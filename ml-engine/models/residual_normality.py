
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

OUTPUT_DIR = Path("ml-engine/outputs")

df = pd.read_csv(
    OUTPUT_DIR / "linear_regression_error_analysis.csv"
)

residuals = df["error"].dropna()

# Shapiro-Wilk normality test
statistic, p_value = stats.shapiro(residuals)

print("\nRESIDUAL NORMALITY ANALYSIS")
print("---------------------------")
print("Shapiro-Wilk Statistic:", round(statistic, 6))
print("P-value:", round(p_value, 6))

if p_value < 0.05:
    print("Conclusion: Residuals significantly deviate from normality.")
else:
    print("Conclusion: No significant evidence against normality.")

# Q-Q Plot
plt.figure(figsize=(8, 6))
stats.probplot(residuals, dist="norm", plot=plt)
plt.title("Q-Q Plot - Linear Regression V1 Residuals")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "residual_qq_plot_v1.png")
plt.close()

print("\nGenerated: residual_qq_plot_v1.png")
