SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS vendor_rank
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY vendor_rank;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS normal_rank,
    DENSE_RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS dense_rank
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY normal_rank;

SELECT
    vendor,
    currency,
    COUNT(*) AS overdue_invoice_count,
    SUM(amount) AS total_unpaid_amount
FROM invoices
WHERE payment_status = 'Unpaid'
  AND CURRENT_DATE - invoice_date > 90
GROUP BY vendor, currency
ORDER BY overdue_invoice_count DESC
LIMIT 5;

SELECT
    CASE
        WHEN CURRENT_DATE - invoice_date <= 30 THEN '0-30 Days'
        WHEN CURRENT_DATE - invoice_date <= 60 THEN '31-60 Days'
        WHEN CURRENT_DATE - invoice_date <= 90 THEN '61-90 Days'
        ELSE 'Over 90 Days'
    END AS ageing_bucket,
    COUNT(*) AS unpaid_invoice_count
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY ageing_bucket
ORDER BY
    MIN(CURRENT_DATE - invoice_date);

SELECT
    vendor,
    currency,
    COUNT(*) AS overdue_invoice_count,
    SUM(amount) AS total_unpaid_amount
FROM invoices
WHERE payment_status = 'Unpaid'
  AND CURRENT_DATE - invoice_date > 90
GROUP BY vendor, currency
ORDER BY overdue_invoice_count DESC
LIMIT 5;

WITH ageing_analysis AS (
    SELECT
        currency,
        amount,
        CASE
            WHEN CURRENT_DATE - invoice_date <= 30 THEN '0-30 Days'
            WHEN CURRENT_DATE - invoice_date <= 60 THEN '31-60 Days'
            WHEN CURRENT_DATE - invoice_date <= 90 THEN '61-90 Days'
            ELSE 'Over 90 Days'
        END AS ageing_bucket
    FROM invoices
    WHERE payment_status = 'Unpaid'
)
SELECT
    currency,
    ageing_bucket,
    COUNT(*) AS unpaid_invoice_count,
    SUM(amount) AS total_unpaid_amount,
    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (PARTITION BY currency),
        2
    ) AS percentage_of_currency_total
FROM ageing_analysis
GROUP BY currency, ageing_bucket
ORDER BY currency, ageing_bucket;