
import pandas as pd

# STEP 1: Load prepared invoice dataset

df = pd.read_csv("02_Data/prepared_invoice_dataset.csv")

# Convert invoice_date into a proper date format

df["invoice_date"] = pd.to_datetime(df["invoice_date"])

print("INVOICE DATASET LOADED SUCCESSFULLY!")

print("\nTotal Invoices:", len(df))

print("\nFirst 5 Invoice Dates:")
print(df[["invoice_id", "vendor", "invoice_date"]].head())


# STEP 2: Create synthetic cut-off test invoices

test_invoices = pd.DataFrame([
    {
        "invoice_id": "CUT9001",
        "vendor": "Bosch",
        "invoice_date": "2026-03-30",
        "recording_date": "2026-04-05",
        "amount": 150000
    },
    {
        "invoice_id": "CUT9002",
        "vendor": "SAP",
        "invoice_date": "2026-03-10",
        "recording_date": "2026-03-15",
        "amount": 80000
    }
])

# Convert both date columns into date format

test_invoices["invoice_date"] = pd.to_datetime(
    test_invoices["invoice_date"]
)

test_invoices["recording_date"] = pd.to_datetime(
    test_invoices["recording_date"]
)

print("\nFINANCIAL YEAR-END TEST INVOICES:")
print(test_invoices)

# STEP 3: Identify financial year

def get_financial_year(date):

    if date.month >= 4:
        return str(date.year) + "-" + str(date.year + 1)

    else:
        return str(date.year - 1) + "-" + str(date.year)


# Identify financial year using invoice date

test_invoices["invoice_financial_year"] = (
    test_invoices["invoice_date"].apply(get_financial_year)
)

# Identify financial year using recording date

test_invoices["recording_financial_year"] = (
    test_invoices["recording_date"].apply(get_financial_year)
)

print("\nFINANCIAL YEAR COMPARISON:")

print(test_invoices[
    [
        "invoice_id",
        "invoice_date",
        "recording_date",
        "invoice_financial_year",
        "recording_financial_year"
    ]
])

# STEP 4: Identify potential cut-off issues

test_invoices["cutoff_status"] = test_invoices.apply(
    lambda row: (
        "Potential Cut-off Issue"
        if row["invoice_financial_year"] != row["recording_financial_year"]
        else "Normal"
    ),
    axis=1
)

print("\nCUT-OFF SCREENING RESULTS:")

print(test_invoices[
    [
        "invoice_id",
        "invoice_financial_year",
        "recording_financial_year",
        "cutoff_status"
    ]
])

# STEP 5: Save cut-off screening results

output_file = "02_Data/cutoff_detection_results.csv"

test_invoices.to_csv(output_file, index=False)

print("\nCUT-OFF AUDIT RESULTS SAVED SUCCESSFULLY!")

print("File Location:", output_file)

# Generate a small audit summary

print("\nCUT-OFF AUDIT SUMMARY")

print("Total Test Invoices:", len(test_invoices))

print(
    "Potential Cut-off Issues:",
    (test_invoices["cutoff_status"] == "Potential Cut-off Issue").sum()
)

print(
    "Normal Invoices:",
    (test_invoices["cutoff_status"] == "Normal").sum()
)
