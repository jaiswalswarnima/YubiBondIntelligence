
import pandas as pd
import numpy as np
from pathlib import Path

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "ml-engine"
    / "data"
    / "processed"
    / "bond_yield_features.csv"
)

# Load processed dataset
df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])

# Separate features and target
X = df.drop(columns=["date", "target_next_month_10y"])
y = df["target_next_month_10y"]

# Chronological 80-20 train-test split
split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("===== DATA SPLIT =====")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Training period:", df["date"].iloc[0], "to", df["date"].iloc[split_index - 1])
print("Testing period:", df["date"].iloc[split_index], "to", df["date"].iloc[-1])

# Train baseline Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Generate predictions
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\n===== MODEL PERFORMANCE =====")
print(f"MAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2 Score: {r2:.4f}")

# Compare actual and predicted values
results = pd.DataFrame({
    "Date": df["date"].iloc[split_index:].values,
    "Actual_Yield": y_test.values,
    "Predicted_Yield": y_pred
})

print("\n===== PREDICTION COMPARISON =====")
print(results.head(10).to_string(index=False))

# Save predictions
OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

results.to_csv(OUTPUT_DIR / "linear_regression_predictions.csv", index=False)

print("\nPredictions saved successfully.")
