
"""DuckDB analytics engine with bounded query-result caching."""

from pathlib import Path
from functools import lru_cache

import duckdb


class DuckDBAnalytics:

    def __init__(self, csv_path, cache_size=128):
        self.csv_path = Path(csv_path).resolve()

        if not self.csv_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.csv_path}"
            )

        self.connection = duckdb.connect(":memory:")

        self.connection.execute(
            """
            CREATE TABLE businesses AS
            SELECT * FROM read_csv_auto(?)
            """,
            [str(self.csv_path)]
        )

        self._cached_query = lru_cache(
            maxsize=cache_size
        )(self._execute_query)

    def _execute_query(self, sql):
        """Execute SQL and return a Pandas DataFrame."""
        return self.connection.execute(sql).df()

    def query(self, sql):
        """Execute an uncached SQL query."""
        self.clear_cache()
        return self._execute_query(sql)

    def cached_query(self, sql):
        """Execute SQL with result caching."""
        return self._cached_query(sql).copy()

    def clear_cache(self):
        """Clear cached query results."""
        self._cached_query.cache_clear()

    def cache_info(self):
        """Return cache performance statistics."""
        return self._cached_query.cache_info()

    def close(self):
        """Clear cache and close connection."""
        self.clear_cache()
        self.connection.close()
