# YubiBond Intelligence

**AI-Powered Bond Analytics & Yield Forecasting Platform**

YubiBond Intelligence is a bond analytics project that combines a
Python-based machine learning workflow for forecasting Indian government
bond yields with a Java-based component for deterministic bond cash-flow
scheduling and pricing.

The machine learning component studies historical Government of India
securities (G-Sec) yield-curve data and predicts the next month's
10-year yield. The Java component models contractual bond cash flows and
calculates bond prices using deterministic financial logic.

> **Important:** The ML model forecasts a market yield. It does not
> replace contractual bond valuation or provide investment advice. The
> Java pricing component is separate from the Python forecasting
> pipeline in the current project version.

## Project objectives

-   Explore historical Indian G-Sec yield-curve behaviour.
-   Engineer time-series features from historical yield observations.
-   Train and compare forecasting models using chronological evaluation.
-   Benchmark ML forecasts against a persistence baseline.
-   Present market trends and model evaluation in a Streamlit dashboard.
-   Demonstrate deterministic bond cash-flow scheduling and pricing in
    Java.

## Technology stack

  Area                Tools
  ------------------- -------------------
  Programming         Python, Java
  Data analysis       Pandas, NumPy
  Machine learning    Scikit-learn
  Dashboard           Streamlit, Plotly
  Model persistence   Pickle
  Version control     Git, GitHub

## Dataset

The project uses historical Indian Government Securities yield-curve
data.

-   Source: [India G-Sec Yield Curve
    dataset](https://measure.thisindianlife.today/data/rates-gsec-curve/)
-   Local file: `data/india_gsec_yield_curve.csv`
-   Historical coverage in the source file used for this project: April
    1996 to August 2026.
-   Forecast target: next month's 10-year Government of India securities
    yield.

The dataset contains yields across multiple maturities. The target is a
yield forecast, not an individual bond's traded price.

## Machine learning workflow

1.  **Exploratory data analysis:** inspect the time range, missing
    values, yield distributions, trends and relationships across
    maturities.
2.  **Feature engineering:** create lagged yields, yield changes,
    rolling statistics and maturity spreads.
3.  **Chronological split:** preserve time order when separating
    training and test observations.
4.  **Model training:** train Linear Regression and Random Forest
    models.
5.  **Baseline comparison:** compare forecasts with a persistence
    baseline that uses the current month's 10-year yield as the
    next-month estimate.
6.  **Evaluation and diagnostics:** review MAE, RMSE, R², yearly errors
    and residual diagnostics.
7.  **Dashboard:** visualize the historical market data and model
    evaluation.

### Model comparison

The following results use the **same 70-observation test period (October
2020--July 2026)** for a fair comparison.

  Model                         MAE       RMSE         R²
  ---------------------- ---------- ---------- ----------
  Linear Regression V1     0.105632   0.135652   0.887864
  Persistence Baseline     0.108630   0.135681   0.887816
  Linear Regression V2     0.109531   0.144174   0.873332

On this common test period, Linear Regression V1 performs marginally
better than the persistence baseline. The improvement is small, so the
results should be interpreted conservatively. The Random Forest
experiment did not outperform these alternatives.

**Selected forecasting model:** Linear Regression V1, based on the fair
comparison above.

## Dashboard

The Streamlit dashboard provides:

-   Market overview and latest available 10-year yield
-   Historical 10-year yield trend
-   Yield curve across maturities
-   Model evaluation metrics
-   Actual-versus-predicted yield visualization
-   Fair model comparison
-   Year-wise error analysis

Run the dashboard from the repository root:

``` bash
python -m pip install streamlit plotly pandas numpy scikit-learn
python -m streamlit run app.py
```

## Java bond component

The Java source code contains bond and cash-flow models, a cash-flow
scheduler and a bond pricing service. This component demonstrates
deterministic cash-flow generation and bond pricing.

The Java pricing logic is conceptually distinct from the ML
yield-forecasting workflow. The current repository should not be
interpreted as a fully integrated production system.

## Repository structure

``` text
YubiBondIntelligence/
├── app.py
├── pom.xml
├── data/
│   └── india_gsec_yield_curve.csv
├── ml-engine/
│   ├── data/
│   │   └── processed/
│   ├── data_processing/
│   │   ├── eda.py
│   │   └── feature_engineering.py
│   ├── models/
│   │   ├── train_model.py
│   │   ├── train_random_forest.py
│   │   ├── train_linear_regression_v2.py
│   │   └── ...
│   ├── outputs/
│   └── saved_models/
└── src/
    └── main/java/
        ├── Main.java
        ├── model/
        └── service/
```

## Run locally

### 1. Clone the repository

``` bash
git clone https://github.com/jaiswalswarnima/YubiBondIntelligence.git
cd YubiBondIntelligence
```

### 2. Create and activate a Python virtual environment

``` bash
python -m venv ml-engine/venv
```

Windows PowerShell:

``` powershell
.\ml-engine\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

``` bash
python -m pip install pandas numpy scikit-learn streamlit plotly matplotlib
```

### 4. Launch the dashboard

``` bash
python -m streamlit run app.py
```

## Evaluation notes and limitations

-   Evaluation uses chronological splits rather than random shuffling to
    respect the time-series structure.
-   The persistence baseline is strong for this target; the selected
    Linear Regression V1 model improves only marginally on the common
    test period.
-   Historical yield data alone cannot capture every macroeconomic,
    policy, liquidity or market event that affects bond yields.
-   Backtest performance does not guarantee future forecasting
    performance.
-   The dashboard presents historical data and saved evaluation outputs;
    it is not a live market-data or live inference service.
-   The Java pricing component and Python ML pipeline are separate in
    the current version.
-   This project is for educational and portfolio demonstration
    purposes, not personalized investment advice.

## Future improvements

-   Add walk-forward validation and ongoing out-of-sample monitoring.
-   Integrate additional macroeconomic and market indicators.
-   Add explainability and feature-contribution analysis.
-   Expose model inference through an API and integrate the Python and
    Java components.
-   Add automated tests and reproducible dependency management.

## Author

**Swarnima Jaiswal**\
B.Tech, Computer Science and Engineering (Artificial Intelligence &
Machine Learning)\
VIT Bhopal University

GitHub: [jaiswalswarnima](https://github.com/jaiswalswarnima)
