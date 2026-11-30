# Project Demo Script — Indian Property Listings EDA

## 1. Introduction
Hello. This project demonstrates an Exploratory Data Analysis of Indian property listings. The objective is to identify patterns in city-wise listings, property pricing, transaction types, and market duration.

## 2. Dataset Overview
The dataset contains 600 property listings, 15 columns, and records from January 2023 to December 2024.

## 3. Data Validation
The analysis checks required columns, date validity, missing values, and duplicate listing IDs. The dataset contains zero missing values and zero duplicate listing IDs.

## 4. Demonstration Flow

### Step 1 — Run the analysis
Execute:

`python week-11-day-5-stakeholder-report\notebooks\stakeholder_eda.py`

### Step 2 — Show dataset overview
Explain the record count, columns, date range, and validation results.

### Step 3 — Show city-wise distribution
Open `01_listings_by_city.png`.
Highlight Chennai, which has 93 listings.

### Step 4 — Show property pricing
Open `02_median_price_by_type.png`.
Explain that villas have the highest median listed price at ₹506.43 lakh.

### Step 5 — Compare transaction types
Open `03_transaction_distribution.png`.
Explain the distribution of 463 Sale listings and 137 Rent listings.

### Step 6 — Explain market duration
Open `04_market_duration_by_type.png`.
Highlight the 200.5-day median duration for Commercial properties.

### Step 7 — Explain sold-flag distribution
Open `05_sold_flag_distribution.png`.
Explain that 209 records have sold = 1. This is a dataset flag, not a verified conversion rate.

### Step 8 — Show monthly trends
Open `06_monthly_listing_trend.png`.
Discuss how listing counts vary across the 24 months.

## 5. Conclusion
The analysis provides a descriptive overview of the supplied property listings. It identifies differences across cities and property types and provides reproducible summary tables and visualisations.

## 6. Known Limitations
The analysis is descriptive, does not establish causal relationships, and does not independently verify the business meaning of the sold flag.
