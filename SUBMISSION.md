# YubiBond Intelligence
## Yubi Engineering Campus Challenge Submission

Candidate: Swarnima Jaiswal  
College: VIT Bhopal University  
College Roll Number: 23BAI11285 
Selected Problem: Problem Statement 1 — High-Precision Bond Pricing Engine
Repository: https://github.com/jaiswalswarnima/YubiBondIntelligence  
Frozen Commit SHA: 89d5b172c984989d421f62a7fa459e5a7b5de09e

## 1. Problem Definition and Use Case

Bond valuation requires reliable cash-flow generation and discounting, while market yield analysis helps understand changing interest-rate conditions. This project demonstrates two complementary components: a deterministic Java bond-pricing module and a Python machine-learning workflow for forecasting Indian Government Securities (G-Sec) yields.

The ML target is the next month's 10-year G-Sec yield. It is a yield forecast, not a prediction of an individual bond's traded price.

## 2. Architecture

The project has two separate components:

- Java pricing engine: Models bond details and cash flows, generates regular coupon schedules, and calculates present value using periodic yield discounting.
- Python ML pipeline: Performs exploratory analysis, time-series feature engineering, chronological model evaluation, and comparison against a persistence baseline.
- Streamlit dashboard: Displays historical yield trends, yield-curve analysis, model evaluation, actual-versus-predicted results, and year-wise errors.

The components are currently separate and are not presented as a fully integrated production system.

## 3. Algorithms and Data Structures

The Java component uses immutable bond attributes, BigDecimal arithmetic, LocalDate, and cash-flow records. The scheduler generates regular payment dates and adds principal repayment at maturity. The pricing service discounts cash flows using periodic compounding and validates input cash flows and their chronological order.

The ML workflow uses lagged yields, yield changes, rolling statistics, and maturity spreads. Linear Regression and Random Forest experiments are compared with a persistence baseline using chronological evaluation.

## 4. Dataset and Empirical Evaluation

The dataset contains historical Indian G-Sec yield-curve observations from April 1996 to August 2026, across multiple maturities.

On a common 70-observation test period (October 2020–July 2026):

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression V1 | 0.105632 | 0.135652 | 0.887864 |
| Persistence Baseline | 0.108630 | 0.135681 | 0.887816 |
| Linear Regression V2 | 0.109531 | 0.144174 | 0.873332 |

Linear Regression V1 marginally outperformed the persistence baseline. The improvement is small and is interpreted conservatively.

## 5. Validation and Engineering Considerations

The Java implementation includes input validation for bond attributes, cash-flow amounts, payment frequency, yield values, and cash-flow ordering. Automated JUnit tests cover valid bond creation, invalid inputs, pricing calculations, negative yields, null cash flows, and unsorted cash flows.

The scheduler derives payment dates from the original issue date and period number to avoid cumulative month-stepping drift.

## 6. Limitations and Trade-offs

The current pricing implementation supports regular schedules and periodic-yield discounting. It does not yet implement settlement-date-based discounting, ACT/ACT or 30/360 day-count conventions, irregular coupon stubs, holiday calendars, accrued interest, or clean/dirty price separation. Price elasticity of demand is also not implemented.

The ML pipeline uses historical yield data and does not include all macroeconomic, liquidity, policy, or market drivers. The dashboard is based on saved data and evaluation outputs, not live market feeds.

These limitations define the current prototype's scope and the next engineering improvements.

## 7. AI Assistance Audit Log

AI assistance was used for code review, test design, debugging, and documentation support.

One issue identified during review was the risk of cumulative date drift when repeatedly advancing a payment date with plusMonths(). The scheduler was revised to calculate each payment date from the original issue date and the period number. Another test mismatch occurred when negative yields were permitted by the pricing logic but an older test still expected them to be rejected; the test expectation was updated to match the intended validation rule.

All generated suggestions were reviewed and tested before being incorporated.

## 8. Future Improvements

Planned improvements include settlement-date-based valuation, configurable day-count conventions, irregular schedules, accrued-interest calculations, additional market indicators, walk-forward validation, and integration between the Java and Python components.