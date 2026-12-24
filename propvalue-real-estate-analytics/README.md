# PropValue Real Estate Analytics
Reproducible internship prototype for the Cynaris PropValue client brief, Harsh Sanchaniya.

## Scope and source
The Cynaris provided data dictionary describes the 4,500 transactions and three Pune micro-markets as synthetic and fictional. Only the three-row synthetic micro-market reference is included here; retain the 4,500-row transaction file privately for authorized mentor review. Do not use the results as real property valuations or investment advice.

## Acceptance criteria
* Price trend MAPE <18%: achieved 1.35% across 18 held-out market-months (Baner 1.49%, Kharadi 0.73%, Wakad 1.82%). Target refers to monthly median market trends, not transaction-level predictions.
* Coverage: Baner (1,477), Kharadi (1,504), Wakad (1,519).
* Valuation API: local FastAPI endpoint POST /valuation, validated through 8 checks; no hosted endpoint claimed.
* Interactive map dashboard: self-contained geographic coordinate dashboard with market/year filters, hover, pan/zoom and comparison charts. No street basemap or public deployment claimed.
* GitHub documentation: This folder includes the setup guide, source code, tests, cleaned three-row reference CSV, and aggregate visual snapshots.

## Run locally
Python 3.11+ recommended. Place the official private transaction file at data/p131_transactions.csv. The cleaned p131_micro_markets.csv reference is included at this folder root. Run all commands from this folder. Then:
```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install -r requirements.txt
python analysis.py
python dashboard.py
python test_api.py
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```
Open outputs/dashboard.html in a browser; use http://127.0.0.1:8000/docs for the local API.

Example request:
```json
{"micro_market":"Baner","valuation_date":"2026-11-01","bhk":2,"area_sqft":1000,"floor":5,"age_years":8,"parking":1}
```
POST to /valuation; inputs outside observed ranges return HTTP 422. /health returns service status. The API returns estimated rate, total estimated value, an empirical residual range, and an explicit synthetic-data disclaimer.

## Method
Validate unique transaction and market IDs, schema/key coverage, dates, missing values, price formula, coordinates and positive area/rate; join on market_id. For each market, aggregate monthly median price per sq ft. Train OLS on Dec 2023–May 2026; forecast June–Nov 2026 without future observations. Evaluate against held-out monthly actuals with MAPE, MAE and RMSE, compare against the last-training-month baseline. Wakad naive baseline outperforms linear trend; future model choice should be decided using a separate validation period.
Valuation uses market, month index, BHK, area, floor, age and parking to estimate INR/sq ft. Validate with the same temporal cutoff (3,781 training, 719 test transactions), then refit on all records for historical estimates. Rate MAPE: 4.85%, MAE: INR 509/sq ft; empirical 5th/95th residual range is not a calibrated guarantee.
SQL queries in market_queries.sql reproduce market-level summaries (mean rates), monthly volume and mean rates, key integrity and coordinates.

## Structure
analysis.py — validation, metrics, temporal model, charts
api.py — FastAPI endpoint; test_api.py — local API checks
dashboard.py / dashboard_template.html — interactive offline map and KPI dashboard
market_queries.sql — SQLite source checks
outputs/ — generated evidence; no tracked raw files or confidential credentials
data/ — private transaction data; excluded from Git
p131_micro_markets.csv — cleaned synthetic reference, three unique market IDs and coordinates
market_comparison.png / trend_validation.png — aggregate validation visuals

## Limitations and next actions
Synthetic three-market data, descriptive and model performance not externally generalizable; sample selection and omitted variables may bias estimates. Validate with verified real transactions, independent time splits and external comparables, monitor MAPE and error by market. Obtain mentor review, resolve hosting, and maintain the repository without uploading raw client data or secret keys.

## Key visuals

![Market comparison](market_comparison.png)

![Temporal validation](trend_validation.png)
