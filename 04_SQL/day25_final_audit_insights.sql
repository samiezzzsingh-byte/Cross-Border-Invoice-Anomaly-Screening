-- 1. Overall invoice and payment status counts

SELECT
    COUNT(*) AS total_invoices,
    COUNT(*) FILTER (WHERE payment_status = 'Paid') AS paid_invoices,
    COUNT(*) FILTER (WHERE payment_status = 'Unpaid') AS unpaid_invoices,
    COUNT(*) FILTER (WHERE payment_status = 'Pending') AS pending_invoices
FROM invoices;

SELECT
    currency,
    COUNT(*) AS total_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Paid'
    ) AS paid_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Unpaid'
    ) AS unpaid_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Pending'
    ) AS pending_invoices,
    ROUND(SUM(amount), 2) AS total_invoice_amount,
    ROUND(
        SUM(amount) FILTER (
            WHERE payment_status = 'Unpaid'
        ), 2
    ) AS unpaid_exposure
FROM invoices
GROUP BY currency
ORDER BY currency;

SELECT
    vendor,
    currency,
    COUNT(*) AS total_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Unpaid'
    ) AS unpaid_invoices,
    ROUND(
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*), 2
    ) AS unpaid_percentage
FROM invoices
GROUP BY vendor, currency
ORDER BY unpaid_percentage DESC;

SELECT
    vendor,
    currency,
    COUNT(*) AS unpaid_invoice_count,
    ROUND(SUM(amount), 2) AS unpaid_exposure,
    ROUND(AVG(amount), 2) AS average_unpaid_amount
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY vendor, currency
ORDER BY currency, unpaid_exposure DESC;

SELECT
    invoice_id,
    vendor,
    currency,
    amount,
    invoice_date,
    CURRENT_DATE - invoice_date AS invoice_age_days,
    CASE
        WHEN amount > 300000
         AND CURRENT_DATE - invoice_date > 90
            THEN 'High'
        WHEN amount > 200000
         AND CURRENT_DATE - invoice_date > 60
            THEN 'Medium'
        ELSE 'Low'
    END AS priority
FROM invoices
WHERE payment_status = 'Unpaid'
ORDER BY
    CASE
        WHEN amount > 300000
         AND CURRENT_DATE - invoice_date > 90 THEN 1
        WHEN amount > 200000
         AND CURRENT_DATE - invoice_date > 60 THEN 2
        ELSE 3
    END,
    amount DESC;

SELECT
    currency,
    CASE
        WHEN amount > 300000
         AND CURRENT_DATE - invoice_date > 90
            THEN 'High'
        WHEN amount > 200000
         AND CURRENT_DATE - invoice_date > 60
            THEN 'Medium'
        ELSE 'Low'
    END AS priority,
    COUNT(*) AS invoice_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY currency, priority
ORDER BY currency, priority;
