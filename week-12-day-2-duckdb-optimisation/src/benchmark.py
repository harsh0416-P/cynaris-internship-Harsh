
"""Benchmark Pandas vs DuckDB on 100K rows."""

import sys
import time
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY2_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(DAY2_DIR / "src"))

from duckdb_engine import DuckDBAnalytics

DATASET = DAY2_DIR / "data" / "indian_business_100k.csv"


def measure_time(function, iterations=10):
    """Measure average execution time in milliseconds."""
    timings = []

    for _ in range(iterations):
        start = time.perf_counter()
        function()
        timings.append((time.perf_counter() - start) * 1000)

    return sum(timings) / len(timings)


def main():
    df = pd.read_csv(DATASET)
    engine = DuckDBAnalytics(DATASET)

    queries = {
        "City aggregation": """
            SELECT city,
                   COUNT(*) AS listings,
                   AVG(total_price_lakh) AS avg_price
            FROM businesses
            GROUP BY city
        """,
        "Property aggregation": """
            SELECT type,
                   AVG(area_sqft) AS avg_area,
                   AVG(total_price_lakh) AS avg_price
            FROM businesses
            GROUP BY type
        """,
        "Transaction aggregation": """
            SELECT transaction_type,
                   COUNT(*) AS total,
                   AVG(total_price_lakh) AS avg_price
            FROM businesses
            GROUP BY transaction_type
        """
    }

    pandas_operations = {
        "City aggregation": lambda: df.groupby("city").agg(
            listings=("listing_id", "count"),
            avg_price=("total_price_lakh", "mean")
        ),
        "Property aggregation": lambda: df.groupby("type").agg(
            avg_area=("area_sqft", "mean"),
            avg_price=("total_price_lakh", "mean")
        ),
        "Transaction aggregation": lambda: df.groupby(
            "transaction_type"
        ).agg(
            total=("listing_id", "count"),
            avg_price=("total_price_lakh", "mean")
        )
    }

    results = []

    try:
        print("DATASET ROWS:", len(df))
        print("\n100K ROW PERFORMANCE BENCHMARK")
        print("=" * 65)

        for name, sql in queries.items():
            pandas_ms = measure_time(pandas_operations[name])
            duckdb_ms = measure_time(lambda: engine.query(sql))

            results.append({
                "Query": name,
                "Pandas_ms": round(pandas_ms, 4),
                "DuckDB_ms": round(duckdb_ms, 4),
                "Speedup": round(pandas_ms / duckdb_ms, 2),
                "Faster_engine": (
                    "Pandas" if pandas_ms < duckdb_ms
                    else "DuckDB"
                )
            })

        results_df = pd.DataFrame(results)

        results_df.to_csv(
            DAY2_DIR / "outputs" / "benchmark_100k_results.csv",
            index=False
        )

        print(results_df.to_string(index=False))
        print("\nResults saved successfully.")

    finally:
        engine.close()


if __name__ == "__main__":
    main()
