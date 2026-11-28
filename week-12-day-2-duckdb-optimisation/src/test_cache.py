
"""Test DuckDB query-result caching."""

import sys
from pathlib import Path

DAY2_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DAY2_DIR / "src"))

from duckdb_engine import DuckDBAnalytics


DATASET = DAY2_DIR / "data" / "indian_business_100k.csv"


def main():
    engine = DuckDBAnalytics(DATASET, cache_size=10)

    sql = """
        SELECT city, COUNT(*) AS total_listings
        FROM businesses
        GROUP BY city
        ORDER BY total_listings DESC
    """

    try:
        print("CACHE TEST")
        print("=" * 50)

        first = engine.cached_query(sql)
        print("\nFirst execution:")
        print(engine.cache_info())

        second = engine.cached_query(sql)
        print("\nSecond execution:")
        print(engine.cache_info())

        # Modify returned DataFrame to test cache isolation.
        first.iloc[0, 1] = -999

        third = engine.cached_query(sql)

        assert third.iloc[0, 1] != -999
        assert len(third) > 0

        print("\nCache isolation: PASSED")
        print("Cached result remains unchanged.")

        info = engine.cache_info()

        assert info.hits >= 2
        assert info.misses == 1

        print("\nAll cache tests PASSED.")

    finally:
        engine.close()


if __name__ == "__main__":
    main()
