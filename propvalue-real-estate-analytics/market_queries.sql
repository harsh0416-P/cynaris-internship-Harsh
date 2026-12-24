-- SQLite SQL: import two CSVs as transactions and micro_markets.
SELECT m.micro_market, COUNT(*) AS transactions,
       ROUND(AVG(t.price_per_sqft),2) AS mean_rate_inr_sqft,
       ROUND(AVG(t.price_inr)/100000.0,2) AS mean_value_lakh
FROM transactions t JOIN micro_markets m ON t.market_id=m.market_id
GROUP BY m.micro_market ORDER BY mean_rate_inr_sqft DESC;

SELECT m.micro_market, SUBSTR(t.txn_date,1,7) AS month,
       COUNT(*) AS transactions, ROUND(AVG(t.price_per_sqft),2) AS mean_rate_inr_sqft
FROM transactions t JOIN micro_markets m ON t.market_id=m.market_id
GROUP BY m.micro_market, SUBSTR(t.txn_date,1,7) ORDER BY month,m.micro_market;

SELECT COUNT(*) AS unmatched FROM transactions t LEFT JOIN micro_markets m
ON t.market_id=m.market_id WHERE m.market_id IS NULL;

SELECT market_id, latitude, longitude, txn_date, price_per_sqft, price_inr
FROM transactions WHERE latitude BETWEEN -90 AND 90 AND longitude BETWEEN -180 AND 180;
