-- DAY 20: SQL AUDIT FINDINGS REPORT 
-- Test 1: High-value unpaid invoices

SELECT
    invoice_id,
    vendor,
    amount,
    currency,
    invoice_date,
    payment_status
FROM invoices
WHERE payment_status = 'Unpaid'
  AND amount > 200000
ORDER BY amount DESC;

-- Test 2: High-value unpaid exposure by vendor

SELECT
    vendor,
    currency,
    COUNT(*) AS invoice_count,
    SUM(amount) AS total_unpaid_exposure
FROM invoices
WHERE payment_status = 'Unpaid'
  AND amount > 200000
GROUP BY vendor, currency
ORDER BY total_unpaid_exposure DESC;

-- Test 3: High-value unpaid invoices older than 90 days

SELECT
    invoice_id,
    vendor,
    amount,
    currency,
    invoice_date,
    CURRENT_DATE - invoice_date AS invoice_age_days
FROM invoices
WHERE payment_status = 'Unpaid'
  AND amount > 200000
  AND CURRENT_DATE - invoice_date > 90
ORDER BY amount DESC;

-- Test 4: Unpaid invoice priority classification

SELECT
    invoice_id,
    vendor,
    amount,
    currency,
    invoice_date,
    CURRENT_DATE - invoice_date AS invoice_age_days,
    CASE
        WHEN amount > 300000
             AND CURRENT_DATE - invoice_date > 90
            THEN 'High Priority'
        WHEN amount > 200000
             AND CURRENT_DATE - invoice_date > 60
            THEN 'Medium Priority'
        ELSE 'Low Priority'
    END AS review_priority
FROM invoices
WHERE payment_status = 'Unpaid'
ORDER BY amount DESC;

-- Test 5: Summary of unpaid invoice priorities

WITH priority_analysis AS (
    SELECT
        CASE
            WHEN amount > 300000
                 AND CURRENT_DATE - invoice_date > 90
                THEN 'High Priority'
            WHEN amount > 200000
                 AND CURRENT_DATE - invoice_date > 60
                THEN 'Medium Priority'
            ELSE 'Low Priority'
        END AS review_priority
    FROM invoices
    WHERE payment_status = 'Unpaid'
)
SELECT
    review_priority,
    COUNT(*) AS invoice_count
FROM priority_analysis
GROUP BY review_priority
ORDER BY
    CASE review_priority
        WHEN 'High Priority' THEN 1
        WHEN 'Medium Priority' THEN 2
        ELSE 3
    END;

-- Test 6: High-priority invoices by vendor

SELECT
    vendor,
    currency,
    COUNT(*) AS high_priority_count,
    SUM(amount) AS total_exposure
FROM invoices
WHERE payment_status = 'Unpaid'
  AND amount > 300000
  AND CURRENT_DATE - invoice_date > 90
GROUP BY vendor, currency
ORDER BY high_priority_count DESC;

SELECT
    currency,
    CASE
        WHEN amount > 300000
             AND CURRENT_DATE - invoice_date > 90
            THEN 'High Priority'
        WHEN amount > 200000
             AND CURRENT_DATE - invoice_date > 60
            THEN 'Medium Priority'
        ELSE 'Low Priority'
    END AS review_priority,
    COUNT(*) AS invoice_count,
    SUM(amount) AS total_amount
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY currency, review_priority
ORDER BY currency, review_priority;

SELECT
    currency,
    COUNT(*) AS unpaid_invoices,
    SUM(amount) AS total_unpaid_amount
FROM invoices
WHERE payment_status = 'Unpaid'
GROUP BY currency
ORDER BY currency;
