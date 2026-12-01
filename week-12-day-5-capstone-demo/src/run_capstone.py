from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]

COMPONENTS = [
    (
        "Production EDA Pipeline",
        ROOT / "week-12-day-1-production-architecture/src/production_pipeline.py",
    ),
    (
        "DuckDB Analytics",
        ROOT / "week-12-day-2-duckdb-optimisation/src/run_analysis.py",
    ),
    (
        "Security Audit",
        ROOT / "week-12-day-3-security-audit/src/security_audit.py",
    ),
    (
        "Final EDA Demo Validation",
        ROOT / "week-12-day-4-final-documentation/demo/run_demo.py",
    ),
]

REQUIRED_OUTPUTS = [
    ROOT / "week-12-day-1-production-architecture/outputs/analysis_summary.json",
    ROOT / "week-12-day-2-duckdb-optimisation/outputs/city_analysis.csv",
    ROOT / "week-12-day-3-security-audit/outputs/security_audit_report.json",
    ROOT / "week-11-day-5-stakeholder-report/outputs/analysis_summary.json",
]


def run_component(name, script):
    print(f"\n{'=' * 65}")
    print(f"RUNNING: {name}")
    print("=" * 65)

    if not script.is_file():
        raise FileNotFoundError(f"Component not found: {script}")

    subprocess.run(
        [sys.executable, str(script)],
        cwd=ROOT,
        check=True,
    )

    print(f"PASSED: {name}")


def validate_outputs():
    print(f"\n{'=' * 65}")
    print("CAPSTONE OUTPUT VALIDATION")
    print("=" * 65)

    missing = []

    for output in REQUIRED_OUTPUTS:
        if output.is_file() and output.stat().st_size > 0:
            print(f"[OK] {output.relative_to(ROOT)}")
        else:
            print(f"[MISSING] {output.relative_to(ROOT)}")
            missing.append(output)

    if missing:
        raise RuntimeError(
            f"{len(missing)} required output(s) missing or empty."
        )

    print("\nALL CAPSTONE COMPONENTS COMPLETED SUCCESSFULLY")


def main():
    print("CYNARIS — AI DATA ANALYST PLATFORM")
    print("Integrated Week 12 Capstone Demonstration")

    for name, script in COMPONENTS:
        run_component(name, script)

    validate_outputs()


if __name__ == "__main__":
    main()


