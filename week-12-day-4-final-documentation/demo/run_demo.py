from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]

ANALYSIS_SCRIPT = (
    ROOT / "week-11-day-5-stakeholder-report"
    / "notebooks" / "stakeholder_eda.py"
)

OUTPUT_DIR = (
    ROOT / "week-11-day-5-stakeholder-report"
    / "outputs"
)

CHART_DIR = OUTPUT_DIR / "charts"

EXPECTED_CSV_COUNT = 7

EXPECTED_CHARTS = [
    "01_listings_by_city.png",
    "02_median_price_by_type.png",
    "03_transaction_distribution.png",
    "04_market_duration_by_type.png",
    "05_sold_flag_distribution.png",
    "06_monthly_listing_trend.png",
]


def main():
    if not ANALYSIS_SCRIPT.exists():
        raise FileNotFoundError(
            f"EDA script not found: {ANALYSIS_SCRIPT}"
        )

    print("Running stakeholder EDA...")

    subprocess.run(
        [sys.executable, str(ANALYSIS_SCRIPT)],
        cwd=ROOT,
        check=True
    )

    csv_files = list(OUTPUT_DIR.glob("*.csv"))
    missing_charts = [
        chart for chart in EXPECTED_CHARTS
        if not (CHART_DIR / chart).exists()
    ]

    json_file = OUTPUT_DIR / "analysis_summary.json"

    print("\nDEMO OUTPUT VALIDATION")
    print(f"CSV summaries: {len(csv_files)}")
    print(f"Expected charts: {len(EXPECTED_CHARTS)}")
    print(f"Missing charts: {len(missing_charts)}")
    print(f"JSON summary: {'present' if json_file.exists() else 'missing'}")

    if len(csv_files) != EXPECTED_CSV_COUNT:
        raise RuntimeError("Unexpected CSV summary count.")

    if missing_charts:
        raise RuntimeError(
            f"Missing chart files: {missing_charts}"
        )

    if not json_file.exists():
        raise RuntimeError("JSON summary is missing.")

    print("\nDEMO OUTPUT VALIDATION PASSED")


if __name__ == "__main__":
    main()