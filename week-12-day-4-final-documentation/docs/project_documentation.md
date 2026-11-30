# Project Documentation — Indian Property Listings EDA

## 1. Objective
Analyse Indian property listing data to understand listing distribution, property pricing, transaction types, market duration, sold-flag patterns, and monthly listing trends.

## 2. Dataset Description
The dataset contains 600 records and 15 columns.

| Column | Description |
|---|---|
| listing_id | Unique listing identifier |
| city | City of the property |
| locality | Property locality |
| type | Property type |
| area_sqft | Property area in square feet |
| price_per_sqft | Price per square foot |
| total_price_lakh | Total property price in lakh |
| age_years | Property age |
| floor | Floor number |
| parking | Parking indicator |
| furnished | Furnishing information |
| listed_date | Listing date |
| days_on_market | Days on market |
| transaction_type | Sale or Rent |
| sold | Dataset sold flag |

## 3. Data Validation
The analysis validates required columns, converts listing dates to datetime, and checks duplicate listing IDs.

Observed results:
- Records: 600
- Columns: 15
- Missing values: 0
- Duplicate listing IDs: 0
- Date range: 2 January 2023 to 30 December 2024

## 4. Analytical Methodology
Seven summary datasets are generated:
1. City-wise listing distribution
2. Property-type pricing
3. Sale versus Rent comparison
4. Market duration by property type
5. Sold-flag distribution
6. Sold-flag distribution by city
7. Monthly listing trend

The analysis uses Pandas groupby, aggregation, descriptive statistics, and monthly resampling.

## 5. Key Results
- Chennai recorded the most listings: 93.
- Villas had the highest median listed price: ₹506.43 lakh.
- Pune had the highest sold-flag share: 43.04%.
- Commercial properties had the longest median market duration: 200.5 days.
- Sale listings numbered 463; Rent listings numbered 137.
- 209 records had sold = 1, representing 34.83% of all records.

## 6. Visualisations
Six charts are generated:
1. Listings by city
2. Median price by property type
3. Sale versus Rent distribution
4. Median market duration by property type
5. Sold-flag distribution
6. Monthly listing trend

## 7. Output Files
Seven CSV summary tables and one JSON summary are saved in the existing Week 11 outputs directory. Six charts are saved in its charts subdirectory.

## 8. Technology Stack
- Python
- Pandas
- Matplotlib
- JSON
- pathlib

## 9. Limitations and Responsible Interpretation
- The analysis is descriptive and does not establish causation.
- The meaning of the sold flag is not independently verified.
- Sold-flag percentages must not be described as verified conversion rates.
- No predictive model or future price estimate is produced.
- Results represent the supplied dataset and may not represent the entire Indian property market.

## 10. Reproducibility
Run the analysis from the repository root:

`python week-11-day-5-stakeholder-report\notebooks\stakeholder_eda.py`

The script regenerates the CSV tables, charts, and JSON summary.
