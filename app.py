
from pathlib import Path

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parent
ML = ROOT / "ml-engine"
DATA = ROOT / "data" / "india_gsec_yield_curve.csv"
OUTPUT = ML / "outputs"

st.set_page_config(
    page_title="YubiBond Intelligence",
    page_icon="📈",
    layout="wide"
)

@st.cache_data
def load_csv(path):
    return pd.read_csv(path)

st.title("📈 YubiBond Intelligence")
st.subheader("AI-Powered Bond Analytics & Intelligent Pricing Platform")
st.caption("Indian Government Securities | Machine Learning Analytics")

# Market data
df = load_csv(DATA)
df["date"] = pd.to_datetime(df["date"])

yield_col = "Government bond yield, 10 years to maturity"
valid = df.dropna(subset=[yield_col])

latest = valid.iloc[-1]

st.header("Market Overview")

c1, c2, c3 = st.columns(3)
c1.metric("Latest 10Y G-Sec Yield", f"{latest[yield_col]:.2f}%")
c2.metric("Latest Observation", latest["date"].strftime("%d %b %Y"))
c3.metric("Historical Records", f"{len(valid)}")

# Historical yield trend
st.header("10-Year Yield Trend")

fig = px.line(
    valid,
    x="date",
    y=yield_col,
    labels={"date": "Date", yield_col: "Yield (%)"},
    title="Historical 10-Year Government Bond Yield"
)
st.plotly_chart(fig, use_container_width=True)

# Yield curve
st.header("Yield Curve Analysis")

maturity_columns = [
    c for c in df.columns
    if c.startswith("Government bond yield,")
]

selected_date = st.selectbox(
    "Select observation date",
    valid["date"].dt.strftime("%Y-%m-%d").tolist()[::-1]
)

row = df[df["date"].dt.strftime("%Y-%m-%d") == selected_date].iloc[0]

curve_data = []
for column in maturity_columns:
    maturity = int(column.split(",")[1].strip().split()[0])
    value = row[column]
    if pd.notna(value):
        curve_data.append({"Maturity (Years)": maturity, "Yield (%)": value})

curve = pd.DataFrame(curve_data).sort_values("Maturity (Years)")

fig_curve = px.line(
    curve,
    x="Maturity (Years)",
    y="Yield (%)",
    markers=True,
    title=f"Government Securities Yield Curve — {selected_date}"
)
st.plotly_chart(fig_curve, use_container_width=True)

# Model evaluation
st.header("Machine Learning Model Evaluation")

metrics_path = OUTPUT / "final_model_evaluation.csv"

if metrics_path.exists():
    metrics = load_csv(metrics_path)
    st.dataframe(metrics, use_container_width=True)

# Actual vs predicted
prediction_path = OUTPUT / "linear_regression_predictions.csv"

if prediction_path.exists():
    predictions = load_csv(prediction_path)

    date_col = next(c for c in predictions.columns if "date" in c.lower())
    actual_col = next(c for c in predictions.columns if "actual" in c.lower())
    predicted_col = next(c for c in predictions.columns if "predicted" in c.lower())

    predictions[date_col] = pd.to_datetime(predictions[date_col])

    actual = predictions[actual_col]
    predicted = predictions[predicted_col]

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    r2 = r2_score(actual, predicted)

    a, b, c = st.columns(3)
    a.metric("Linear Regression MAE", f"{mae:.4f}")
    b.metric("Linear Regression RMSE", f"{rmse:.4f}")
    c.metric("Linear Regression R²", f"{r2:.4f}")

    chart_data = predictions[[date_col, actual_col, predicted_col]].melt(
        id_vars=date_col,
        var_name="Series",
        value_name="Yield (%)"
    )

    fig_prediction = px.line(
        chart_data,
        x=date_col,
        y="Yield (%)",
        color="Series",
        title="Actual vs Predicted 10-Year Yield"
    )
    st.plotly_chart(fig_prediction, use_container_width=True)

# Fair comparison
comparison_path = OUTPUT / "fair_model_comparison.csv"

if comparison_path.exists():
    st.header("Fair Model Comparison")
    comparison = load_csv(comparison_path)
    st.dataframe(comparison, use_container_width=True)

# Error analysis
error_path = OUTPUT / "yearly_error_analysis.csv"

if error_path.exists():
    st.header("Year-wise Prediction Error Analysis")
    errors = load_csv(error_path)
    st.dataframe(errors, use_container_width=True)

# Disclaimer
st.divider()
st.caption(
    "Disclaimer: This platform is for educational and analytical purposes. "
    "Yield forecasts are not investment recommendations."
)
