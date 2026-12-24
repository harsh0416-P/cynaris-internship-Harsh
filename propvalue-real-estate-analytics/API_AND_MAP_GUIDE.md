# Week 11 — API and interactive map review guide

## Local valuation API
From this project directory install dependencies and generate the model with the official private transaction data:
```bash
python -m pip install -r requirements.txt
python analysis.py
python test_api.py
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```
The public repository contains the reference CSV. Put the official transactions at `data/p131_transactions.csv`. The mentor-only Week 11 ZIP also includes the generated model in `outputs/valuation_model.json`, so a local API demonstration can run without regenerating the model.

| Method | Local endpoint | Purpose |
|---|---|---|
| GET | http://127.0.0.1:8000/health | Service status and supported markets |
| GET | http://127.0.0.1:8000/docs | Interactive OpenAPI / Swagger UI |
| GET | http://127.0.0.1:8000/openapi.json | Machine-readable endpoint contract |
| POST | http://127.0.0.1:8000/valuation | Estimate a property from a JSON request |

Example POST JSON:
```json
{"micro_market":"Baner","valuation_date":"2026-11-01","bhk":2,"area_sqft":1000,"floor":5,"age_years":8,"parking":1}
```
Verified response: HTTP 200; estimated INR 11,787.95 per sq ft; estimated total INR 11,787,948; empirical range INR 10,722,804–12,839,227. Valid estimates exist for Baner, Kharadi and Wakad; invalid market, date, area and BHK return HTTP 422. Health, docs and OpenAPI responses are tested. These are synthetic estimates and the residual range is not guaranteed.

## Interactive map
Unzip the mentor-only Week 11 submission and open `outputs/dashboard.html` directly in a local browser; it is self-contained and works offline, with no API keys or external tile service required. Select a micro-market or year to update coordinate points, count, median rate, median value, comparison table and monthly plot. Hover/click points to inspect them, use +/- to zoom, drag to pan and Reset to restore all 4,500 synthetic points. `outputs/map_preview.png` is a static preview, not a browser screenshot. The public `market_map.html` is a separate downloadable aggregate-only three-market map preview, with no transaction-level data. For full source, run `python dashboard.py` after analysis.

`node test_dashboard.js` executes the real dashboard JavaScript against DOM test doubles: nine logic checks cover initial records, all market filters, year filter, hover/click, zoom/reset, pan and reset. Those checks are not real-browser usability tests. Browser usability and deployment remain to be reviewed. No public API endpoint or live hosted dashboard is claimed.

## Acceptance checks
* Monthly median price-trend MAPE: 1.35% pooled, each market below 18% on six chronological held-out months.
* Micro-markets: 3/3, 4,500 synthetic transactions.
* API: 8 functional checks plus HTTP 200 for docs and OpenAPI.
* Interactive map: implemented, offline HTML included and 9 logic checks passed; real-browser and hosting review remain.
* GitHub: cleaned reference, aggregate charts, source and this guide published.

Please review the evidence as the client business head, confirm acceptance of the local prototype, and advise on deployment and map UX.
