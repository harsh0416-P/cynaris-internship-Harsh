# W12D5 — Integrated Capstone Demo Report

## 1. Project Objective

The objective of this capstone is to demonstrate the complete AI Data Analyst Platform by integrating the Week 12 analytics components into one executable workflow.

## 2. Integrated Components

1. **Production EDA Pipeline:** Data ingestion, validation, business summaries, visualizations, and logging.
2. **DuckDB Analytics:** Five analytical SQL queries, CSV exports, and query-result caching.
3. **Security Audit:** Dataset integrity checks, sensitive-column checks, credential-pattern scanning, and environment-file protection.
4. **Final EDA Demo:** Stakeholder analysis, summary exports, charts, and output validation.

## 3. Dataset Overview

| Metric | Result |
|---|---:|
| Total records | 600 |
| Total columns | 15 |
| Number of cities | 8 |
| Missing values | 0 |
| Duplicate listing IDs | 0 |
| Start date | 2023-01-02 |
| End date | 2024-12-30 |

## 4. Execution Instructions

Run the integrated capstone from the repository root:

```bash
python week-12-day-5-capstone-demo/src/run_capstone.py
```

The runner executes all four components sequentially and validates representative output files.

## 5. Execution Results

| Component | Result |
|---|---|
| Production EDA pipeline | Passed |
| DuckDB analytical queries | Passed |
| DuckDB cache test | Passed |
| Security audit | Passed |
| Final EDA validation | Passed |
| Integrated output validation | Passed |

**Final execution message:** ALL CAPSTONE COMPONENTS COMPLETED SUCCESSFULLY.

## 6. Key Analytical Observations

- Chennai recorded the highest listing count with 93 listings.
- Villa listings had the highest average property price at approximately ₹502.21 lakh.
- The dataset contained 463 sale listings and 137 rental listings.
- Pune recorded the highest observed `sold = 1` share at approximately 43.04%.

These observations are descriptive findings from the supplied dataset, not proof of market-wide trends or verified conversion rates.

## 7. Security Audit Results

The configured security audit completed with zero findings.

This result means no issues were detected by the checks implemented in the audit. It does not establish that the platform is completely secure or replace a professional penetration test.

## 8. Technical Decisions

- Reused existing Week 12 scripts instead of duplicating analysis logic.
- Used Python's `subprocess` module to orchestrate independent components.
- Used `check=True` to stop execution when a component fails.
- Used repository-relative paths for portability.
- Validated critical generated output files after execution.

## 9. Challenges and Solutions

**Challenge:** The initial integrated runner resolved the repository root incorrectly.

**Solution:** Corrected the root path calculation using the appropriate parent directory. The integrated runner then executed all components successfully.

## 10. Limitations

- The dataset contains only 600 property listings and eight cities.
- The 100K benchmark uses repeated source records and does not represent 100K independent properties.
- The `sold` flag is not independently verified as a market conversion metric.
- The security audit covers configured static checks only.
- Results should not be generalized to the entire Indian property market.

## 11. Future Improvements

- Add automated integration tests.
- Build a unified interactive dashboard.
- Add configurable component execution.
- Expand security testing.
- Improve statistical analysis and business metric definitions.

## 12. Conclusion

The W12D5 capstone successfully integrates the production EDA pipeline, DuckDB analytics, security audit, and final EDA validation into one executable demonstration.

All four components executed successfully, and the required output validation checks passed on 30 November 2026.