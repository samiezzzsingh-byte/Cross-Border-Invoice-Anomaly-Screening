SELECT
    vendor,
    currency,
    COUNT(*) FILTER (
        WHERE payment_status = 'Unpaid'
    ) AS unpaid_invoice_count,
    COALESCE(
        SUM(amount) FILTER (
            WHERE payment_status = 'Unpaid'
        ), 0
    ) AS total_unpaid_exposure,
    ROUND(
        AVG(amount) FILTER (
            WHERE payment_status = 'Unpaid'
        ), 2
    ) AS average_unpaid_amount,
    ROUND(
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*), 2
    ) AS unpaid_percentage
FROM invoices
GROUP BY vendor, currency
ORDER BY total_unpaid_exposure DESC;

SELECT
    vendor,
    currency,
    COUNT(*) FILTER (
        WHERE payment_status = 'Unpaid'
    ) AS unpaid_invoice_count,
    ROUND(
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*), 2
    ) AS unpaid_percentage,
    (
        CASE
            WHEN COUNT(*) FILTER (
                WHERE payment_status = 'Unpaid'
            ) >= 10 THEN 1
            ELSE 0
        END
        +
        CASE
            WHEN COUNT(*) FILTER (
                WHERE payment_status = 'Unpaid'
            ) * 100.0 / COUNT(*) >= 50 THEN 1
            ELSE 0
        END
    ) AS risk_score,
    CASE
        WHEN (
            CASE WHEN COUNT(*) FILTER (
                WHERE payment_status = 'Unpaid'
            ) >= 10 THEN 1 ELSE 0 END
            +
            CASE WHEN COUNT(*) FILTER (
                WHERE payment_status = 'Unpaid'
            ) * 100.0 / COUNT(*) >= 50 THEN 1 ELSE 0 END
        ) = 2 THEN 'High'
        WHEN (
            CASE WHEN COUNT(*) FILTER (
                WHERE payment_status = 'Unpaid'
            ) >= 10 THEN 1 ELSE 0 END
            +
            CASE WHEN COUNT(*) FILTER (
                WHERE payment_status = 'Unpaid'
            ) * 100.0 / COUNT(*) >= 50 THEN 1 ELSE 0 END
        ) = 1 THEN 'Medium'
        ELSE 'Low'
    END AS risk_category
FROM invoices
GROUP BY vendor, currency
ORDER BY risk_score DESC, vendor;

WITH vendor_scores AS (
    SELECT
        vendor,
        currency,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS unpaid_invoice_count,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*) AS unpaid_percentage
    FROM invoices
    GROUP BY vendor, currency
),
classified_vendors AS (
    SELECT
        vendor,
        currency,
        CASE
            WHEN unpaid_invoice_count >= 10
                 AND unpaid_percentage >= 50 THEN 'High'
            WHEN unpaid_invoice_count >= 10
                 OR unpaid_percentage >= 50 THEN 'Medium'
            ELSE 'Low'
        END AS risk_category
    FROM vendor_scores
)
SELECT
    risk_category,
    COUNT(*) AS vendor_currency_combinations
FROM classified_vendors
GROUP BY risk_category
ORDER BY
    CASE risk_category
        WHEN 'High' THEN 1
        WHEN 'Medium' THEN 2
        ELSE 3
    END;

WITH vendor_scores AS (
    SELECT
        vendor,
        currency,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS unpaid_invoice_count,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*) AS unpaid_percentage,
        SUM(amount) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS total_unpaid_exposure
    FROM invoices
    GROUP BY vendor, currency
)
SELECT
    vendor,
    currency,
    unpaid_invoice_count,
    ROUND(unpaid_percentage, 2) AS unpaid_percentage,
    total_unpaid_exposure
FROM vendor_scores
WHERE unpaid_invoice_count >= 10
  AND unpaid_percentage >= 50
ORDER BY total_unpaid_exposure DESC;

WITH vendor_scores AS (
    SELECT
        vendor,
        currency,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS unpaid_invoice_count,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*) AS unpaid_percentage
    FROM invoices
    GROUP BY vendor, currency
),
risk_scores AS (
    SELECT
        vendor,
        currency,
        unpaid_invoice_count,
        ROUND(unpaid_percentage, 2) AS unpaid_percentage,
        CASE WHEN unpaid_invoice_count >= 10 THEN 1 ELSE 0 END
        +
        CASE WHEN unpaid_percentage >= 50 THEN 1 ELSE 0 END
        AS risk_score
    FROM vendor_scores
)
SELECT
    vendor,
    currency,
    unpaid_invoice_count,
    unpaid_percentage,
    risk_score,
    DENSE_RANK() OVER (
        ORDER BY risk_score DESC
    ) AS risk_rank
FROM risk_scores
ORDER BY risk_rank, vendor;

WITH vendor_scores AS (
    SELECT
        vendor,
        currency,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS unpaid_invoice_count,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*) AS unpaid_percentage,
        SUM(amount) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS total_unpaid_exposure
    FROM invoices
    GROUP BY vendor, currency
),
high_risk AS (
    SELECT *
    FROM vendor_scores
    WHERE unpaid_invoice_count >= 10
      AND unpaid_percentage >= 50
)
SELECT
    currency,
    COUNT(*) AS high_risk_vendor_combinations,
    SUM(total_unpaid_exposure) AS high_risk_unpaid_exposure
FROM high_risk
GROUP BY currency
ORDER BY currency;

WITH vendor_scores AS (
    SELECT
        vendor,
        currency,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) AS unpaid_invoice_count,
        COUNT(*) FILTER (
            WHERE payment_status = 'Unpaid'
        ) * 100.0 / COUNT(*) AS unpaid_percentage
    FROM invoices
    GROUP BY vendor, currency
),
classified_vendors AS (
    SELECT
        vendor,
        currency,
        CASE
            WHEN unpaid_invoice_count >= 10
                 AND unpaid_percentage >= 50 THEN 'High'
            WHEN unpaid_invoice_count >= 10
                 OR unpaid_percentage >= 50 THEN 'Medium'
            ELSE 'Low'
        END AS risk_category
    FROM vendor_scores
)
SELECT
    risk_category,
    COUNT(*) AS vendor_currency_combinations,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2
    ) AS percentage_of_total
FROM classified_vendors
GROUP BY risk_category
ORDER BY
    CASE risk_category
        WHEN 'High' THEN 1
        WHEN 'Medium' THEN 2
        ELSE 3
    END;
