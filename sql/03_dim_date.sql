INSERT INTO analytics.dim_date
(
    date_key,
    full_date,
    year,
    quarter,
    month,
    month_name,
    week,
    day
)
SELECT
    TO_CHAR(d, 'YYYYMMDD')::INTEGER,
    d,
    EXTRACT(YEAR FROM d)::INTEGER,
    EXTRACT(QUARTER FROM d)::INTEGER,
    EXTRACT(MONTH FROM d)::INTEGER,
    TO_CHAR(d, 'Month'),
    EXTRACT(WEEK FROM d)::INTEGER,
    EXTRACT(DAY FROM d)::INTEGER
FROM generate_series(
    '2025-01-01'::DATE,
    '2025-12-31'::DATE,
    INTERVAL '1 day'
) AS d
ON CONFLICT (date_key) DO NOTHING;