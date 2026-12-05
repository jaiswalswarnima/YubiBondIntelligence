
import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT / "ml-engine" / "data" /
    "processed" / "bond_yield_features.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "ml-engine" / "outputs"
MODEL_DIR = PROJECT_ROOT / "ml-engine" / "saved_models"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])

# Separate features and target
X = df.drop(columns=["date", "target_next_month_10y"])
y = df["target_next_month_10y"]

# Chronological 80:20 split
split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

# Initialize Random Forest
rf_model = RandomForestRegressor(
    n_estimators=300,
    max_depth=8,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

# Train model
rf_model.fit(X_train, y_train)

# Predictions
y_pred = rf_model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("===== RANDOM FOREST PERFORMANCE =====")
print(f"MAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2 Score: {r2:.4f}")

# Prediction comparison
results = pd.DataFrame({
    "Date": df["date"].iloc[split_index:].values,
    "Actual_Yield": y_test.values,
    "Predicted_Yield": y_pred
})

print("\n===== PREDICTION COMPARISON =====")
print(results.head(10).to_string(index=False))

# Feature importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf_model.feature_importances_
}).sort_values(by="Importance", ascending=False)

print("\n===== TOP 10 IMPORTANT FEATURES =====")
print(importance.head(10).to_string(index=False))

# Save predictions, model and feature importance
results.to_csv(
    OUTPUT_DIR / "random_forest_predictions.csv",
    index=False
)

importance.to_csv(
    OUTPUT_DIR / "random_forest_feature_importance.csv",
    index=False
)

joblib.dump(
    rf_model,
    MODEL_DIR / "random_forest_model.pkl"
)

print("\nModel saved successfully.")
print("Predictions and feature importance saved successfully.")
