
import pandas as pd

# STEP 1: Load prepared dataset
df = pd.read_csv("02_Data/prepared_invoice_dataset.csv")

print("======================================")
print("    NEAR-DUPLICATE INVOICE SCREENING")
print("======================================")

print("\nDataset Loaded Successfully!")
print("Total Invoices:", len(df))


# STEP 2: Create test invoices
# Add two similar invoices for testing

test_invoices = pd.DataFrame([
    {
        "invoice_id": "TEST9001",
        "vendor": "Bosch",
        "amount": 50000,
        "currency": "INR",
        "invoice_date": "2026-06-10"
    },
    {
        "invoice_id": "TEST9002",
        "vendor": "Bosch",
        "amount": 50200,
        "currency": "INR",
        "invoice_date": "2026-06-10"
    }
])

test_df = pd.concat(
    [df, test_invoices],
    ignore_index=True
)


# STEP 3: Identify possible near-duplicate pairs

near_duplicate_pairs = []

for i in range(len(test_df)):

    for j in range(i + 1, len(test_df)):

        invoice1 = test_df.iloc[i]
        invoice2 = test_df.iloc[j]

        if (
            invoice1["vendor"] == invoice2["vendor"]
            and invoice1["currency"] == invoice2["currency"]
            and invoice1["invoice_date"] == invoice2["invoice_date"]
            and invoice1["invoice_id"] != invoice2["invoice_id"]
        ):

            amount_difference = abs(
                invoice1["amount"] - invoice2["amount"]
            )

            if amount_difference <= 500:

                near_duplicate_pairs.append({
                    "invoice_id_1": invoice1["invoice_id"],
                    "invoice_id_2": invoice2["invoice_id"],
                    "vendor": invoice1["vendor"],
                    "amount_1": invoice1["amount"],
                    "amount_2": invoice2["amount"],
                    "currency": invoice1["currency"],
                    "amount_difference": amount_difference,
                    "invoice_date": invoice1["invoice_date"]
                })


# STEP 4: Display results

results = pd.DataFrame(near_duplicate_pairs)

print("\nNear-Duplicate Screening Results")

print("Possible Duplicate Pairs:", len(results))

if len(results) > 0:

    print("\nFlagged Invoice Pairs:")
    print(results)

else:

    print("No near-duplicate pairs found.")


# STEP 5: Save results

results.to_csv(
    "02_Data/near_duplicate_results.csv",
    index=False
)

print("\nResults Successfully Saved!")

print("\nR2 CONTROL TEST COMPLETED!")


# STEP 6: Classify near-duplicate risk

if len(results) > 0:

    def classify_risk(difference):

        if difference <= 100:
            return "High"

        elif difference <= 300:
            return "Medium"

        else:
            return "Low"

    results["risk_level"] = results[
        "amount_difference"
    ].apply(classify_risk)

    print("\nRISK CLASSIFICATION")

    print(
        results[
            ["invoice_id_1", "invoice_id_2",
             "amount_difference", "risk_level"]
        ]
    )

    # Save updated results
    results.to_csv(
        "02_Data/near_duplicate_results.csv",
        index=False
    )

    print("\nUpdated risk results saved!")

else:

    print("\nNo cases available for risk classification.")


# STEP 7: Generate audit summary

if len(results) > 0:

    print("\n================================")
    print("      AUDIT REVIEW SUMMARY")
    print("================================")

    risk_summary = results["risk_level"].value_counts()

    print("\nCases by Risk Level:")

    print(risk_summary)

    print("\nTotal Cases:", len(results))

    print(
        "High Risk Cases:",
        (results["risk_level"] == "High").sum()
    )

    print(
        "Medium Risk Cases:",
        (results["risk_level"] == "Medium").sum()
    )

    print(
        "Low Risk Cases:",
        (results["risk_level"] == "Low").sum()
    )

    print("\nAudit Summary Generated Successfully!")
