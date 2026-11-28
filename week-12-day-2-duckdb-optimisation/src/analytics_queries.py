
"""Analytical SQL queries for Indian Business Dataset."""

ANALYTICAL_QUERIES = {
    "city_analysis": """
        SELECT city,
               COUNT(*) AS total_listings,
               ROUND(AVG(total_price_lakh), 2) AS avg_price_lakh,
               ROUND(MEDIAN(total_price_lakh), 2) AS median_price_lakh
        FROM businesses
        GROUP BY city
        ORDER BY total_listings DESC
    """,

    "property_type_analysis": """
        SELECT type,
               COUNT(*) AS listing_count,
               ROUND(AVG(area_sqft), 2) AS avg_area_sqft,
               ROUND(AVG(total_price_lakh), 2) AS avg_price_lakh
        FROM businesses
        GROUP BY type
        ORDER BY listing_count DESC
    """,

    "transaction_analysis": """
        SELECT transaction_type,
               COUNT(*) AS total_transactions,
               ROUND(AVG(total_price_lakh), 2) AS avg_price_lakh
        FROM businesses
        GROUP BY transaction_type
        ORDER BY total_transactions DESC
    """,

    "sales_performance": """
        SELECT city,
               COUNT(*) AS total_listings,
               SUM(sold) AS properties_sold,
               ROUND(
                   100.0 * SUM(sold) / NULLIF(COUNT(*), 0), 2
               ) AS conversion_rate_pct
        FROM businesses
        GROUP BY city
        ORDER BY conversion_rate_pct DESC
    """,

    "market_duration_analysis": """
        SELECT type,
               COUNT(*) AS listing_count,
               ROUND(AVG(days_on_market), 2) AS avg_days_on_market,
               MIN(days_on_market) AS min_days,
               MAX(days_on_market) AS max_days
        FROM businesses
        GROUP BY type
        ORDER BY avg_days_on_market DESC
    """
}
