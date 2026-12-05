from pathlib import Path

import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "bond_yield_features_v2.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
MODEL_DIR = BASE_DIR / "models"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load dataset
df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

TARGET = "target_next_month_10y"

# 3. Prepare features and target
df = df.dropna().reset_index(drop=True)

X = df.drop(columns=["date", TARGET])
y = df[TARGET]

# 4. Chronological split (80:20)
split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

dates_test = df["date"].iloc[split_index:].reset_index(drop=True)

# 5. Train model
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Predict
predictions = model.predict(X_test)

# 7. Evaluate
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("\n===== LINEAR REGRESSION V2 =====")
print("Dataset shape:", df.shape)
print("Number of features:", X.shape[1])
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Testing period:", dates_test.iloc[0].date(), "to", dates_test.iloc[-1].date())
print(f"MAE  : {mae:.6f}")
print(f"RMSE : {rmse:.6f}")
print(f"R2   : {r2:.6f}")

# 8. Save predictions
results = pd.DataFrame({
    "date": dates_test,
    "actual_10Y_yield": y_test.reset_index(drop=True),
    "predicted_10Y_yield": predictions
})

results.to_csv(
    OUTPUT_DIR / "linear_regression_v2_predictions.csv",
    index=False
)

# 9. Save trained model
joblib.dump(
    model,
    MODEL_DIR / "linear_regression_v2_model.pkl"
)

# 10. Save metrics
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

print("\nModel, predictions and metrics saved successfully.")
