
import pandas as pd

# STEP 1: Load prepared invoice dataset
df = pd.read_csv("02_Data/prepared_invoice_dataset.csv")

print("====================================")
print("   DUPLICATE INVOICE DETECTION")
print("====================================")

print("\nDataset Loaded Successfully!")
print("Total Invoices:", len(df))


# STEP 2: Check duplicate invoice IDs
duplicate_ids = df[
    df["invoice_id"].duplicated(keep=False)
]

print("\nSTEP 1: Duplicate Invoice ID Check")

print("Total Duplicate Invoice Records:", len(duplicate_ids))


# STEP 3: Display duplicate invoices
if len(duplicate_ids) > 0:

    print("\nDuplicate Invoices Found:")

    print(
        duplicate_ids[
            ["invoice_id", "vendor", "amount",
             "currency", "invoice_date"]
        ].sort_values("invoice_id")
    )

else:

    print("No duplicate invoice IDs found.")


# STEP 4: Save duplicate results
duplicate_ids.to_csv(
    "02_Data/duplicate_invoice_results.csv",
    index=False
)

print("\nDuplicate Screening Results Saved!")

print("\nR1 CONTROL COMPLETED!")


# STEP 5: Create a test dataset with a duplicate

test_df = pd.concat(
    [df, df.iloc[[0]]],
    ignore_index=True
)

print("\nTESTING DUPLICATE DETECTION")

print("Original Invoice Records:", len(df))

print("Test Invoice Records:", len(test_df))


# STEP 6: Detect duplicates in test dataset

test_duplicates = test_df[
    test_df["invoice_id"].duplicated(keep=False)
]

print("Duplicate Records Detected:", len(test_duplicates))

print("\nDuplicate Invoice Details:")

print(
    test_duplicates[
        ["invoice_id", "vendor", "amount", "currency"]
    ]
)

# STEP 7: Detect possible duplicate invoices
# using vendor, amount and invoice date

business_duplicates = test_df[
    test_df.duplicated(
        subset=["vendor", "amount", "currency", "invoice_date"],
        keep=False
    )
]

print("\nBUSINESS DETAIL DUPLICATE CHECK")

print(
    "Possible Duplicate Records:",
    len(business_duplicates)
)

if len(business_duplicates) > 0:

    print("\nPossible Duplicate Invoice Details:")

    print(
        business_duplicates[
            ["invoice_id", "vendor", "amount",
             "currency", "invoice_date"]
        ].sort_values(["vendor", "invoice_date"])
    )

else:

    print("No possible duplicates found.")


# STEP 8: Export business duplicate results

business_duplicates.to_csv(
    "02_Data/business_duplicate_results.csv",
    index=False
)

# STEP 9: Export complete duplicate test results

test_duplicates.to_csv(
    "02_Data/duplicate_id_test_results.csv",
    index=False
)

print("\nAUDIT RESULTS EXPORTED SUCCESSFULLY!")

print("1. business_duplicate_results.csv")
print("2. duplicate_id_test_results.csv")

print("\nDAY 8 COMPLETED!")
