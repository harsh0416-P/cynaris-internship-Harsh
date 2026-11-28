
"""Run all five DuckDB analytical queries on the 100K dataset."""

import sys
from pathlib import Path

DAY2_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DAY2_DIR / "src"))

from duckdb_engine import DuckDBAnalytics
from analytics_queries import ANALYTICAL_QUERIES


DATASET = DAY2_DIR / "data" / "indian_business_100k.csv"
OUTPUT_DIR = DAY2_DIR / "outputs"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    engine = DuckDBAnalytics(DATASET)

    try:
        print("DUCKDB ANALYTICS — 100K DATASET")
        print("=" * 60)

        for query_name, sql in ANALYTICAL_QUERIES.items():
            result = engine.query(sql)

            output_path = OUTPUT_DIR / f"100k_{query_name}.csv"
            result.to_csv(output_path, index=False)

            print(f"\n{query_name.upper()}")
            print(result.to_string(index=False))
            print(f"Saved: {output_path}")

        print("\nAll five 100K analytical queries completed successfully.")

    finally:
        engine.close()


if __name__ == "__main__":
    main()
