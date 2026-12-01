# W12D5 — Integrated Capstone Demo Report

## Objective
Integrate the Week 12 analytics components through a single Python entry point.

## Execution
`python week-12-day-5-capstone-demo/src/run_capstone.py`

## Results

| Component | Status |
|---|---|
| Production EDA | Passed |
| DuckDB analytics | Passed |
| DuckDB cache test | Passed |
| Security audit | Passed |
| Final EDA validation | Passed |
| Integrated output validation | Passed |

## Dataset Validation
- 600 rows and 15 columns
- Zero missing values
- Zero duplicate listing IDs
- Date range: 2023-01-02 to 2024-12-30

## Technical Decisions
- Reused existing scripts instead of duplicating analysis logic.
- Used Python subprocess execution to orchestrate components.
- Used `check=True` to stop execution when a component fails.
- Validated generated output files after execution.
- Used repository-relative paths.

## Challenge
The initial runner resolved the repository root incorrectly. The path was corrected, after which the integrated demonstration completed successfully.

## Limitations
- The security audit covers configured static checks only.
- The 100K benchmark uses repeated source records.
- The `sold` flag should not be interpreted as a verified conversion rate.
- Results should not be generalized beyond the supplied dataset.

## Future Improvements
- Add automated integration tests.
- Build a unified dashboard.
- Add configurable component selection.
- Expand security testing.
- Improve business definitions and statistical analysis.

## Final Status
All four components executed successfully and the required output checks passed on 30 November 2026.