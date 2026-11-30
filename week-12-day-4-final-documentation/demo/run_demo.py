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

REQUIRED_CSV_COUNT = 7
REQUIRED_CHART_COUNT = 6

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
    chart_files = list(CHART_DIR.glob("*.png"))
    json_file = OUTPUT_DIR / "analysis_summary.json"

    print("\nDEMO OUTPUT VALIDATION")
    print(f"CSV summaries: {len(csv_files)}")
    print(f"Charts: {len(chart_files)}")
    print(f"JSON summary: {'present' if json_file.exists() else 'missing'}")

    if (
        len(csv_files) != REQUIRED_CSV_COUNT
        or len(chart_files) != REQUIRED_CHART_COUNT
        or not json_file.exists()
    ):
        raise RuntimeError("Demo output validation failed.")

    print("\nDEMO OUTPUT VALIDATION PASSED")

if __name__ == "__main__":
    main()
