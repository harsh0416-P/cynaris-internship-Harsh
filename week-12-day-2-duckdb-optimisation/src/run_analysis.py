
"""Run DuckDB analytics and export results."""

import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY2_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(DAY2_DIR / "src"))

from duckdb_engine import DuckDBAnalytics
from analytics_queries import ANALYTICAL_QUERIES


DATASET_PATH = (
    PROJECT_ROOT
    / "week-12-day-1-production-architecture"
    / "data"
    / "indian_business_data.csv"
)

OUTPUT_DIR = DAY2_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    engine = DuckDBAnalytics(DATASET_PATH)

    try:
        print("\nDUCKDB ANALYTICS")
        print("=" * 60)

        for name, sql in ANALYTICAL_QUERIES.items():
            result = engine.query(sql)

            output_path = OUTPUT_DIR / f"{name}.csv"
            result.to_csv(output_path, index=False)

            print(f"\n{name.upper()}")
            print(result.to_string(index=False))
            print(f"Saved: {output_path}")

        print("\nCACHE TEST")

        sql = ANALYTICAL_QUERIES["city_analysis"]

        engine.cached_query(sql)
        engine.cached_query(sql)

        print("Cache statistics:", engine.cache_info())

        print("\nAll analytical queries completed successfully.")

    finally:
        engine.close()


if __name__ == "__main__":
    main()
