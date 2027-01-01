
import pandas as pd

# STEP 1: Load prepared invoice dataset

df = pd.read_csv("02_Data/prepared_invoice_dataset.csv")

print("======================================")
print("       TAX MISMATCH DETECTION")
print("======================================")

print("\nDataset Loaded Successfully!")
print("Total Invoices:", len(df))


# STEP 2: Calculate expected tax

df["expected_tax"] = (
    df["amount"] * df["tax_rate"] / 100
).round(2)


# STEP 3: Calculate tax difference

df["tax_difference"] = (
    df["tax_amount"] - df["expected_tax"]
).round(2)


# STEP 4: Identify tax mismatches

tax_mismatches = df[
    df["tax_difference"].abs() > 0.01
].copy()

print("\nINITIAL TAX SCREENING")

print("Total Tax Mismatches:", len(tax_mismatches))


# STEP 5: Display mismatches

if len(tax_mismatches) > 0:

    print("\nInvoices Requiring Tax Review:")

    print(
        tax_mismatches[
            ["invoice_id", "vendor", "amount",
             "tax_rate", "tax_amount",
             "expected_tax", "tax_difference"]
        ]
    )

else:

    print("No tax calculation mismatches found.")


# STEP 6: Create test invoices with incorrect tax

test_invoices = pd.DataFrame([
    {
        "invoice_id": "TAX9001",
        "vendor": "Bosch",
        "amount": 100000,
        "currency": "INR",
        "invoice_date": "2026-06-10",
        "tax_rate": 18,
        "tax_amount": 15000
    },
    {
        "invoice_id": "TAX9002",
        "vendor": "SAP",
        "amount": 200000,
        "currency": "EUR",
        "invoice_date": "2026-06-11",
        "tax_rate": 18,
        "tax_amount": 36000
    }
])

test_invoices["expected_tax"] = (
    test_invoices["amount"]
    * test_invoices["tax_rate"] / 100
).round(2)

test_invoices["tax_difference"] = (
    test_invoices["tax_amount"]
    - test_invoices["expected_tax"]
).round(2)


# STEP 7: Detect test mismatches

test_mismatches = test_invoices[
    test_invoices["tax_difference"].abs() > 0.01
]

print("\nTESTING TAX DETECTION")

print("Test Invoices:", len(test_invoices))

print("Tax Mismatches Detected:", len(test_mismatches))

print("\nTest Results:")

print(
    test_mismatches[
        ["invoice_id", "vendor", "amount",
         "tax_amount", "expected_tax", "tax_difference"]
    ]
)


# STEP 8: Save test results

test_mismatches.to_csv(
    "02_Data/tax_mismatch_test_results.csv",
    index=False
)

# STEP 9: Save original dataset screening results

tax_mismatches.to_csv(
    "02_Data/tax_mismatch_results.csv",
    index=False
)

print("\nTax Screening Results Saved Successfully!")

print("\nR6 TAX CONTROL TEST COMPLETED!")


# STEP 10: Classify tax mismatch cases

if len(test_mismatches) > 0:

    def classify_tax_risk(difference):

        if abs(difference) >= 10000:
            return "High"

        elif abs(difference) >= 1000:
            return "Medium"

        else:
            return "Low"

    test_mismatches["risk_level"] = (
        test_mismatches["tax_difference"].apply(
            classify_tax_risk
        )
    )

    print("\nTAX MISMATCH RISK CLASSIFICATION")

    print(
        test_mismatches[
            ["invoice_id", "vendor",
             "tax_difference", "risk_level"]
        ]
    )

    # Save updated test results

    test_mismatches.to_csv(
        "02_Data/tax_mismatch_test_results.csv",
        index=False
    )

    print("\nUpdated Tax Results Saved!")

else:

    print("\nNo tax mismatches available for classification.")


# STEP 11: Generate tax audit summary

print("\n======================================")
print("          TAX AUDIT SUMMARY")
print("======================================")

print("Original Invoices Screened:", len(df))
print("Original Dataset Tax Mismatches:", len(tax_mismatches))
print("Test Invoices:", len(test_invoices))
print("Test Mismatches:", len(test_mismatches))

if len(test_mismatches) > 0:

    print("\nRisk Summary:")
    print(test_mismatches["risk_level"].value_counts())

    print("\nTotal Absolute Tax Difference by Currency:")

    currency_summary = (
        test_mismatches.assign(
            absolute_tax_difference=test_mismatches["tax_difference"].abs()
        )
        .groupby("currency")["absolute_tax_difference"]
        .sum()
        .round(2)
    )

    print(currency_summary)

print("\nTAX AUDIT SUMMARY GENERATED!")
