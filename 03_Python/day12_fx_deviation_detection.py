
import pandas as pd

# STEP 1: Load the prepared invoice dataset

df = pd.read_csv("02_Data/prepared_invoice_dataset.csv")

print("INVOICE DATASET LOADED SUCCESSFULLY!")

print("\nTotal Invoices:", len(df))

print("\nAvailable Columns:")
print(df.columns.tolist())

# Show only the first 5 invoices
print("\nFirst 5 Invoices:")
print(df.head())


# STEP 2: Create synthetic FX test invoices

test_invoices = pd.DataFrame([
    {
        "invoice_id": "FX9001",
        "vendor": "Bosch",
        "currency": "EUR",
        "amount": 1000,
        "approved_fx_rate": 90,
        "recorded_fx_rate": 95
    },
    {
        "invoice_id": "FX9002",
        "vendor": "SAP",
        "currency": "EUR",
        "amount": 2000,
        "approved_fx_rate": 90,
        "recorded_fx_rate": 90
    }
])

print("\nSYNTHETIC FX TEST INVOICES:")
print(test_invoices)


# STEP 3: Calculate expected and recorded INR values

test_invoices["expected_inr"] = (
    test_invoices["amount"] *
    test_invoices["approved_fx_rate"]
)

test_invoices["recorded_inr"] = (
    test_invoices["amount"] *
    test_invoices["recorded_fx_rate"]
)

# Calculate the difference in INR

test_invoices["fx_difference"] = (
    test_invoices["recorded_inr"] -
    test_invoices["expected_inr"]
)

# Calculate percentage deviation

test_invoices["deviation_percentage"] = (
    test_invoices["fx_difference"].abs() /
    test_invoices["expected_inr"] * 100
).round(2)

print("\nFX DEVIATION CALCULATION:")
print(test_invoices[
    [
        "invoice_id",
        "expected_inr",
        "recorded_inr",
        "fx_difference",
        "deviation_percentage"
    ]
])


# STEP 4: Classify FX deviation risk

test_invoices["fx_status"] = test_invoices[
    "deviation_percentage"
].apply(
    lambda x: "Potential FX Deviation" if x > 1 else "Normal"
)

print("\nFX SCREENING RESULTS:")

print(test_invoices[
    [
        "invoice_id",
        "vendor",
        "deviation_percentage",
        "fx_status"
    ]
])

# STEP 5: Save FX screening results

output_file = "02_Data/fx_deviation_results.csv"

test_invoices.to_csv(output_file, index=False)

print("\nFX DEVIATION RESULTS SAVED SUCCESSFULLY!")
print("File Location:", output_file)
