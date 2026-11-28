
"""Generate a 100K-row synthetic benchmark dataset."""

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SOURCE = (
    PROJECT_ROOT
    / "week-12-day-1-production-architecture"
    / "data"
    / "indian_business_data.csv"
)

OUTPUT = (
    PROJECT_ROOT
    / "week-12-day-2-duckdb-optimisation"
    / "data"
    / "indian_business_100k.csv"
)

TARGET_ROWS = 100_000

df = pd.read_csv(SOURCE)

repeats = (TARGET_ROWS // len(df)) + 1

benchmark_df = pd.concat(
    [df] * repeats,
    ignore_index=True
).iloc[:TARGET_ROWS].copy()

# Make listing IDs unique in the expanded dataset.
benchmark_df["listing_id"] = [
    f"BENCH-{i:06d}"
    for i in range(1, TARGET_ROWS + 1)
]

benchmark_df.to_csv(OUTPUT, index=False)

print("Benchmark dataset generated successfully")
print("Rows:", len(benchmark_df))
print("Columns:", len(benchmark_df.columns))
print("Output:", OUTPUT)
print("Source rows:", len(df))
print("Note: Synthetic expansion; repeated source observations.")
