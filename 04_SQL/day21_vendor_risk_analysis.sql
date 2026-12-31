SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    SUM(amount) AS total_unpaid_exposure,
    ROUND(AVG(amount), 2) AS average_invoice_amount
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY total_unpaid_exposure DESC;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
HAVING COUNT(*) >= 10
ORDER BY unpaid_invoice_count DESC;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    ROUND(AVG(amount), 2) AS average_invoice_amount
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
HAVING AVG(amount) > 200000
ORDER BY average_invoice_amount DESC;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    RANK() OVER (
        PARTITION BY currency
        ORDER BY COUNT(*) DESC
    ) AS vendor_rank
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY currency, vendor_rank;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    SUM(amount) AS total_unpaid_exposure,
    DENSE_RANK() OVER (
        PARTITION BY currency
        ORDER BY SUM(amount) DESC
    ) AS exposure_rank
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY currency, exposure_rank;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    SUM(amount) AS total_unpaid_exposure,
    CASE
        WHEN SUM(amount) > 3000000 THEN 'High Exposure'
        WHEN SUM(amount) > 1500000 THEN 'Medium Exposure'
        ELSE 'Low Exposure'
    END AS exposure_category
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY total_unpaid_exposure DESC;

