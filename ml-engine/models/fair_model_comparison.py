
from pathlib import Path
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

OUTPUT_DIR = Path("ml-engine/outputs")

FILES = {
    "Persistence Baseline": "persistence_baseline_predictions.csv",
    "Linear Regression V1": "linear_regression_predictions.csv",
    "Linear Regression V2": "linear_regression_v2_predictions.csv",
}


def load_predictions(filename):
    df = pd.read_csv(OUTPUT_DIR / filename)

    # Normalize column names
    df.columns = [col.strip().lower() for col in df.columns]

    aliases = {
        "date": ["date"],
        "actual": ["actual_yield", "actual_10y_yield"],
        "predicted": ["predicted_yield", "predicted_10y_yield"],
    }

    rename_map = {}
    for standard_name, possible_names in aliases.items():
        for name in possible_names:
            if name in df.columns:
                rename_map[name] = standard_name
                break

    df = df.rename(columns=rename_map)

    required = ["date", "actual", "predicted"]
    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(
            f"{filename} is missing columns: {missing}. "
            f"Available columns: {df.columns.tolist()}"
        )

    df["date"] = pd.to_datetime(df["date"])
    return df[required].copy()


# Load all model predictions
models = {
    name: load_predictions(filename)
    for name, filename in FILES.items()
}

# Find dates common to all three models
common_dates = set(models["Persistence Baseline"]["date"])

for df in models.values():
    common_dates &= set(df["date"])

common_dates = sorted(common_dates)

if not common_dates:
    raise ValueError("No common test dates found across all models.")

print(f"Common test observations: {len(common_dates)}")
print(f"Common test period: {common_dates[0].date()} to {common_dates[-1].date()}")

# Compare predictions on exactly the same dates
results = []

for model_name, df in models.items():
    df = df[df["date"].isin(common_dates)].sort_values("date")

    results.append({
        "Model": model_name,
        "MAE": mean_absolute_error(df["actual"], df["predicted"]),
        "RMSE": mean_squared_error(
            df["actual"], df["predicted"]
        ) ** 0.5,
        "R2": r2_score(df["actual"], df["predicted"]),
        "Observations": len(df),
    })

# Verify actual values are consistent across models
actual_values = []

for model_name, df in models.items():
    subset = (
        df[df["date"].isin(common_dates)]
        .sort_values("date")["actual"]
        .reset_index(drop=True)
    )
    actual_values.append(subset)

for values in actual_values[1:]:
    if not (actual_values[0].round(8) == values.round(8)).all():
        raise ValueError("Actual yield values do not match across models.")

# Save comparison report
comparison = pd.DataFrame(results)
comparison = comparison.sort_values("MAE")

output_file = OUTPUT_DIR / "fair_model_comparison.csv"
comparison.to_csv(output_file, index=False)

print("\nFAIR MODEL COMPARISON")
print(comparison.to_string(index=False))
print(f"\nReport saved to: {output_file}")
