SELECT
    payment_status,
    COUNT(*) AS total_invoices
FROM invoices
GROUP BY payment_status
ORDER BY payment_status;

SELECT
    COUNT(*) FILTER (WHERE invoice_id IS NULL) AS missing_invoice_id,
    COUNT(*) FILTER (WHERE vendor IS NULL) AS missing_vendor,
    COUNT(*) FILTER (WHERE amount IS NULL) AS missing_amount,
    COUNT(*) FILTER (WHERE currency IS NULL) AS missing_currency,
    COUNT(*) FILTER (WHERE invoice_date IS NULL) AS missing_invoice_date,
    COUNT(*) FILTER (WHERE payment_status IS NULL) AS missing_payment_status
FROM invoices;

SELECT
    invoice_id,
    COUNT(*) AS duplicate_count
FROM invoices
GROUP BY invoice_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

SELECT
    invoice_id,
    vendor,
    amount,
    currency
FROM invoices
WHERE amount <= 0
ORDER BY amount;

-- 6. Validate supported currencies

SELECT
    invoice_id,
    currency
FROM invoices
WHERE currency IS NULL
   OR currency NOT IN ('EUR', 'INR')
ORDER BY currency;

SELECT
    MIN(invoice_date) AS earliest_invoice_date,
    MAX(invoice_date) AS latest_invoice_date,
    COUNT(*) AS total_invoices
FROM invoices;

SELECT
    invoice_id,
    vendor,
    amount,
    tax_amount,
    gross_amount,
    ROUND(amount + tax_amount, 2) AS calculated_gross_amount,
    ROUND(gross_amount - (amount + tax_amount), 2) AS difference
FROM invoices
WHERE ABS(gross_amount - (amount + tax_amount)) > 0.01
ORDER BY ABS(gross_amount - (amount + tax_amount)) DESC;

SELECT
    invoice_id,
    vendor,
    invoice_date,
    amount
FROM invoices
WHERE invoice_date > CURRENT_DATE
ORDER BY invoice_date;
