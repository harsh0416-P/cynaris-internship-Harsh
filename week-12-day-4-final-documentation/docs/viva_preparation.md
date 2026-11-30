# Viva Preparation — Indian Property Listings EDA

## 1. What did you build?

I worked on an Exploratory Data Analysis project using Indian property listing data. The analysis processes 600 records across 15 columns and generates seven summary tables, six visualisations, and one JSON summary.

For W12D4, I prepared the final project documentation, architecture explanation, and demonstration guide.

## 2. What were the key technical decisions?

- Used Pandas for data loading, cleaning checks, grouping, and aggregation.
- Used Matplotlib to generate six business-focused charts.
- Used CSV files to export detailed analytical summaries.
- Used JSON to store key analysis metrics.
- Retained the existing EDA implementation instead of creating a duplicate pipeline.

## 3. What was the most challenging part?

Preparing accurate final documentation from an existing analysis pipeline was an important challenge. I verified the actual script, reran the analysis, checked the generated outputs, and ensured that the documented findings matched the execution results.

I also took care not to interpret the sold flag as a verified conversion rate.

## 4. What were the main findings?

- Chennai recorded the highest number of listings: 93.
- Villas had the highest median listed price: ₹506.43 lakh.
- Pune had the highest sold-flag share: 43.04%.
- Commercial properties had the longest median market duration: 200.5 days.
- Sale listings: 463; Rent listings: 137.

## 5. What would you improve next?

- Add an interactive dashboard.
- Perform deeper outlier analysis.
- Analyse relationships between property area and price.
- Add automated data-quality tests.
- Clarify the business definition of the sold flag.
- Add filters for city, locality, and property type.

## 6. What are the limitations?

The analysis is descriptive, not predictive. It does not establish causal relationships, and the dataset may not represent the entire Indian property market.

## 7. How do you run the project?

From the repository root:

`python week-11-day-5-stakeholder-report\notebooks\stakeholder_eda.py`

The script regenerates the CSV summaries, PNG charts, and JSON summary.
