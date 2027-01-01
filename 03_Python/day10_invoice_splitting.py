
import pandas as pd

# STEP 1: Load prepared invoice dataset

df = pd.read_csv("02_Data/prepared_invoice_dataset.csv")

print("======================================")
print("     INVOICE SPLITTING DETECTION")
print("======================================")

print("\nDataset Loaded Successfully!")
print("Total Original Invoices:", len(df))


# STEP 2: Create test invoices

test_invoices = pd.DataFrame([
    {
        "invoice_id": "SPLIT9001",
        "vendor": "Bosch",
        "amount": 95000,
        "currency": "INR",
        "invoice_date": "2026-06-10"
    },
    {
        "invoice_id": "SPLIT9002",
        "vendor": "Bosch",
        "amount": 90000,
        "currency": "INR",
        "invoice_date": "2026-06-12"
    },
    {
        "invoice_id": "SPLIT9003",
        "vendor": "Bosch",
        "amount": 98000,
        "currency": "INR",
        "invoice_date": "2026-06-14"
    }
])

test_df = pd.concat(
    [df, test_invoices],
    ignore_index=True
)


# STEP 3: Set approval threshold

approval_threshold = 100000

print("\nApproval Threshold:", approval_threshold)


# STEP 4: Identify invoices below threshold

below_threshold = test_df[
    test_df["amount"] < approval_threshold
].copy()


# STEP 5: Group invoices by vendor and currency

vendor_summary = (
    below_threshold
    .groupby(["vendor", "currency"])
    .agg(
        invoice_count=("invoice_id", "count"),
        total_amount=("amount", "sum"),
        invoice_ids=("invoice_id", lambda x: ", ".join(x))
    )
    .reset_index()
)


# STEP 6: Flag vendor groups with multiple invoices
# and combined amount above threshold

suspicious_groups = vendor_summary[
    (vendor_summary["invoice_count"] >= 2)
    &
    (vendor_summary["total_amount"] > approval_threshold)
].copy()


# STEP 7: Display results

print("\nPotential Invoice Splitting Cases")

print("Flagged Vendor Groups:", len(suspicious_groups))

if len(suspicious_groups) > 0:

    print("\nFlagged Groups:")

    print(suspicious_groups)

else:

    print("No potential splitting cases found.")


# STEP 8: Save results

suspicious_groups.to_csv(
    "02_Data/invoice_splitting_results.csv",
    index=False
)

print("\nResults Successfully Saved!")

print("\nR3 CONTROL TEST COMPLETED!")


# STEP 9: Improve splitting detection using a 7-day window

test_df["invoice_date"] = pd.to_datetime(
    test_df["invoice_date"]
)

test_df = test_df.sort_values(
    ["vendor", "currency", "invoice_date", "invoice_id"]
)

splitting_cases = []

for (vendor, currency), group in test_df.groupby(
    ["vendor", "currency"]
):

    group = group.reset_index(drop=True)

    for i in range(len(group)):

        start_date = group.loc[i, "invoice_date"]

        window = group[
            (group["invoice_date"] >= start_date)
            &
            (
                group["invoice_date"]
                <= start_date + pd.Timedelta(days=7)
            )
            &
            (group["amount"] < approval_threshold)
        ]

        if len(window) >= 2:

            total_amount = window["amount"].sum()

            if total_amount > approval_threshold:

                splitting_cases.append({
                    "vendor": vendor,
                    "currency": currency,
                    "start_date": start_date,
                    "invoice_count": len(window),
                    "total_amount": total_amount,
                    "invoice_ids": ", ".join(
                        window["invoice_id"].astype(str)
                    )
                })


# STEP 10: Display improved results

improved_results = pd.DataFrame(
    splitting_cases,
    columns=[
        "vendor",
        "currency",
        "start_date",
        "invoice_count",
        "total_amount",
        "invoice_ids"
    ]
)

if not improved_results.empty:

    improved_results = improved_results.drop_duplicates(
        subset=["vendor", "currency", "invoice_ids"]
    )

print("\n7-DAY INVOICE SPLITTING SCREEN")

print("Potential Cases:", len(improved_results))

if not improved_results.empty:
    print(improved_results)

else:
    print("No potential cases found.")


# STEP 11: Save improved results

improved_results.to_csv(
    "02_Data/invoice_splitting_7day_results.csv",
    index=False
)

print("\n7-Day Screening Results Saved!")

# STEP 12: Remove duplicate and overlapping groups

if not improved_results.empty:

    improved_results["invoice_ids"] = (
        improved_results["invoice_ids"].apply(
            lambda x: set(x.split(", "))
        )
    )

    improved_results = improved_results.sort_values(
        "invoice_count",
        ascending=False
    )

    final_cases = []

    for _, row in improved_results.iterrows():

        current_ids = row["invoice_ids"]

        already_reported = False

        for existing in final_cases:

            if current_ids.issubset(existing["invoice_ids"]):
                already_reported = True
                break

        if not already_reported:

            final_cases.append({
                "vendor": row["vendor"],
                "currency": row["currency"],
                "start_date": row["start_date"],
                "invoice_count": row["invoice_count"],
                "total_amount": row["total_amount"],
                "invoice_ids": current_ids
            })

    final_results = pd.DataFrame(final_cases)

    final_results["invoice_ids"] = (
        final_results["invoice_ids"].apply(
            lambda x: ", ".join(sorted(x))
        )
    )

else:

    final_results = improved_results.copy()


# STEP 13: Display final results

print("\nFINAL INVOICE SPLITTING REPORT")

print("Total Potential Cases:", len(final_results))

print(final_results)

# Save final report

final_results.to_csv(
    "02_Data/invoice_splitting_final_results.csv",
    index=False
)

print("\nFinal Report Saved Successfully!")
