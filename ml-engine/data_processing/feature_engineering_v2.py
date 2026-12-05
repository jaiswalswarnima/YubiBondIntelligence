
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "bond_yield_features_v2.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
MODEL_DIR = BASE_DIR / "models"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. Load processed dataset
# --------------------------------------------------
df = pd.read_csv(DATA_PATH)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

print("Dataset shape:", df.shape)
print("Available columns:", df.columns.tolist())

# --------------------------------------------------
# 3. Separate features and target
# --------------------------------------------------
TARGET_COLUMN = "target_10Y"

if TARGET_COLUMN not in df.columns:
    raise ValueError(
        f"Target column '{TARGET_COLUMN}' not found. "
        f"Available columns: {df.columns.tolist()}"
    )

X = df.drop(columns=["date", TARGET_COLUMN])
y = df[TARGET_COLUMN]

# Handle any remaining missing values
data = pd.concat([X, y], axis=1).dropna()

X = data.drop(columns=[TARGET_COLUMN])
y = data[TARGET_COLUMN]

# --------------------------------------------------
# 4. Chronological train-test split
# --------------------------------------------------
split_index = int(len(data) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

dates_test = df.loc[data.index[split_index:], "date"].reset_index(drop=True)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Training period:", df.loc[data.index[0], "date"].date(),
      "to", df.loc[data.index[split_index - 1], "date"].date())
print("Testing period:", dates_test.iloc[0].date(),
      "to", dates_test.iloc[-1].date())

# --------------------------------------------------
# 5. Train Linear Regression
# --------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# --------------------------------------------------
# 6. Make predictions
# --------------------------------------------------
predictions = model.predict(X_test)

# --------------------------------------------------
# 7. Evaluate model
# --------------------------------------------------
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("\n========== LINEAR REGRESSION V2 RESULTS ==========")
print(f"MAE  : {mae:.6f}")
print(f"RMSE : {rmse:.6f}")
print(f"R2   : {r2:.6f}")

# --------------------------------------------------
# 8. Save predictions
# --------------------------------------------------
results = pd.DataFrame({
    "date": dates_test,
    "actual_10Y_yield": y_test.reset_index(drop=True),
    "predicted_10Y_yield": predictions
})

results.to_csv(
    OUTPUT_DIR / "linear_regression_v2_predictions.csv",
    index=False
)

# --------------------------------------------------
# 9. Save model
# --------------------------------------------------
joblib.dump(
    model,
    MODEL_DIR / "linear_regression_v2_model.pkl"
)

# --------------------------------------------------
# 10. Save evaluation metrics
# --------------------------------------------------
metrics = pd.DataFrame([{
    "model": "Linear Regression V2",
    "MAE": mae,
    "RMSE": rmse,
    "R2": r2,
    "training_samples": len(X_train),
    "testing_samples": len(X_test)
}])

metrics.to_csv(
    OUTPUT_DIR / "linear_regression_v2_metrics.csv",
    index=False
)

print("\nFiles saved successfully:")
print("- outputs/linear_regression_v2_predictions.csv")
print("- outputs/linear_regression_v2_metrics.csv")
print("- models/linear_regression_v2_model.pkl")
