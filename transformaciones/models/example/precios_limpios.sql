{{ config(materialized='table') }}

SELECT 
    symbol,
    price_usd,
    price_usd * 0.92 AS price_eur,  -- Simulando conversión a Euro
    timestamp
FROM raw_prices