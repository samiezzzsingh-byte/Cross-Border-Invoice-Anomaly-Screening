-- DAY 17: SQL AUDIT ANALYSIS

-- 1. Check total number of invoices
SELECT COUNT(*) AS total_invoices
FROM invoices;

-- 2. Count invoices by payment status
SELECT
    payment_status,
    COUNT(*) AS total_invoices
FROM invoices
GROUP BY payment_status
ORDER BY total_invoices DESC;

-- 3. Total invoices by currency
SELECT
    currency,
    COUNT(*) AS total_invoices,
    SUM(amount) AS total_amount
FROM invoices
GROUP BY currency
ORDER BY currency;

-- 4. Total invoice amount by currency
SELECT
    currency,
    SUM(amount) AS total_invoice_amount
FROM invoices
GROUP BY currency
ORDER BY currency;

-- 5. Find high-value unpaid invoices
SELECT
    invoice_id,
    vendor,
    amount,
    currency,
    invoice_date
FROM invoices
WHERE payment_status = 'Unpaid'
  AND amount > 200000
ORDER BY amount DESC;

-- 6. Count high-value unpaid invoices by vendor and currency
SELECT
    vendor,
    currency,
    COUNT(*) AS high_value_unpaid_count,
    SUM(amount) AS high_value_unpaid_exposure
FROM invoices
WHERE payment_status = 'Unpaid'
  AND amount > 200000
GROUP BY vendor, currency
ORDER BY high_value_unpaid_count DESC;
