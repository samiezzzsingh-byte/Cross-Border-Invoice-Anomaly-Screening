
import pandas as pd

# STEP 1: Load invoice dataset
df = pd.read_csv("02_Data/invoice_dataset.csv")

print("Dataset loaded successfully!")

# STEP 2: Convert invoice_date into proper date format
df["invoice_date"] = pd.to_datetime(df["invoice_date"])

# STEP 3: Display invoice dates
print("\nInvoice Dates:")
print(df["invoice_date"].head())

# STEP 4: Check the data type
print("\nInvoice Date Data Type:")
print(df["invoice_date"].dtype)

print("\nDay 7 - Step 1 Completed!")


# STEP 5: Separate INR and EUR invoices

inr_invoices = df[df["currency"] == "INR"]

eur_invoices = df[df["currency"] == "EUR"]

print("\nCurrency Analysis")

print("Total INR Invoices:", len(inr_invoices))

print("Total EUR Invoices:", len(eur_invoices))

# STEP 6: Average invoice amount by currency

print("\nAverage Invoice Amount")

print("INR Average:", round(inr_invoices["amount"].mean(), 2))

print("EUR Average:", round(eur_invoices["amount"].mean(), 2))


# STEP 7: Recalculate Gross Amount

df["expected_gross_amount"] = (
    df["amount"] + df["tax_amount"]
).round(2)

# STEP 8: Find Gross Amount Mismatches

df["gross_difference"] = (
    df["gross_amount"] - df["expected_gross_amount"]
).round(2)

gross_mismatches = df[
    df["gross_difference"].abs() > 0.01
]

print("\nGross Amount Verification")

print("Total Gross Amount Mismatches:", len(gross_mismatches))

# STEP 9: Display Mismatches if Found

if len(gross_mismatches) > 0:
    print("\nInvoices with Gross Amount Errors:")
    print(gross_mismatches[
        ["invoice_id", "amount", "tax_amount",
         "gross_amount", "expected_gross_amount"]
    ])
else:
    print("All gross amounts are correctly calculated.")


# STEP 10: Identify High-Value Invoices

inr_high_value = df[
    (df["currency"] == "INR") &
    (df["amount"] > 400000)
]

eur_high_value = df[
    (df["currency"] == "EUR") &
    (df["amount"] > 400000)
]

print("\nHigh-Value Invoice Analysis")

print("High-Value INR Invoices:", len(inr_high_value))

print("High-Value EUR Invoices:", len(eur_high_value))

print("\nHigh-Value Invoice Details:")

print(
    df[
        (df["amount"] > 400000)
    ][["invoice_id", "vendor", "amount", "currency"]]
)

# STEP 11: Save Prepared Dataset

df.to_csv(
    "02_Data/prepared_invoice_dataset.csv",
    index=False
)

print("\nPrepared Dataset Successfully Saved!")

print("Total Records:", len(df))

print("Total Columns:", len(df.columns))

print("\nDAY 7 COMPLETED!")

