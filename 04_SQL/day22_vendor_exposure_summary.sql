SELECT
    currency,
    COUNT(DISTINCT vendor) AS vendors_with_unpaid_invoices,
    COUNT(*) AS total_unpaid_invoices,
    SUM(amount) AS total_unpaid_exposure,
    ROUND(AVG(amount), 2) AS average_unpaid_invoice
FROM invoices
WHERE payment_status = 'Unpaid'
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
        COUNT(*) FILTER (WHERE payment_status = 'Unpaid') * 100.0
        / COUNT(*), 2
    ) AS unpaid_percentage
FROM invoices
GROUP BY vendor, currency
ORDER BY unpaid_percentage DESC;

SELECT
    vendor,
    currency,
    COUNT(*) AS total_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Unpaid'
    ) AS unpaid_invoices,
    ROUND(
        COUNT(*) FILTER (WHERE payment_status = 'Unpaid') * 100.0
        / COUNT(*), 2
    ) AS unpaid_percentage
FROM invoices
GROUP BY vendor, currency
HAVING COUNT(*) FILTER (
    WHERE payment_status = 'Unpaid'
) > 0
ORDER BY unpaid_percentage DESC;

SELECT
    vendor,
    currency,
    COUNT(*) AS total_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Unpaid'
    ) AS unpaid_invoices,
    ROUND(
        COUNT(*) FILTER (WHERE payment_status = 'Unpaid') * 100.0
        / COUNT(*), 2
    ) AS unpaid_percentage
FROM invoices
GROUP BY vendor, currency
ORDER BY unpaid_percentage ASC;

SELECT
    vendor,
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
    ) AS pending_invoices
FROM invoices
GROUP BY vendor, currency
ORDER BY vendor, currency;

SELECT
    vendor,
    currency,
    COUNT(*) AS total_invoices,
    COUNT(*) FILTER (
        WHERE payment_status = 'Paid'
    ) AS paid_invoices,
    ROUND(
        COUNT(*) FILTER (WHERE payment_status = 'Paid') * 100.0
        / COUNT(*), 2
    ) AS payment_completion_percentage
FROM invoices
GROUP BY vendor, currency
ORDER BY payment_completion_percentage ASC;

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
    ROUND(
        COUNT(*) FILTER (WHERE payment_status = 'Paid') * 100.0
        / COUNT(*), 2
    ) AS paid_percentage,
    ROUND(
        COUNT(*) FILTER (WHERE payment_status = 'Unpaid') * 100.0
        / COUNT(*), 2
    ) AS unpaid_percentage
FROM invoices
GROUP BY currency
ORDER BY currency;
