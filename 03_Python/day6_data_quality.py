
import pandas as pd

# STEP 1: Load the invoice dataset
df = pd.read_csv("02_Data/invoice_dataset.csv")

print("================================")
print("   INVOICE DATA QUALITY CHECK")
print("================================")

print("\nSTEP 1: Dataset successfully loaded!")

# STEP 2: Check dataset size
print("\nSTEP 2: Dataset Information")

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))
print("Dataset Shape:", df.shape)

# STEP 3: Display first 5 invoices
print("\nSTEP 3: First 5 Invoices")
print(df.head())

# STEP 4: Check column names
print("\nSTEP 4: Column Names")
print(df.columns.tolist())

# STEP 5: Check missing values
print("\nSTEP 5: Missing Values")
print(df.isnull().sum())

# STEP 6: Check duplicate invoice IDs
print("\nSTEP 6: Duplicate Invoice IDs")

duplicate_ids = df["invoice_id"].duplicated().sum()

print("Total Duplicate Invoice IDs:", duplicate_ids)

# STEP 7: Check duplicate invoice records
print("\nSTEP 7: Duplicate Records")

duplicate_records = df.duplicated().sum()

print("Total Duplicate Records:", duplicate_records)

# STEP 8: Check data types
print("\nSTEP 8: Column Data Types")
print(df.dtypes)

# STEP 9: Check invalid invoice amounts
print("\nSTEP 9: Invalid Invoice Amounts")

invalid_amounts = df[df["amount"] <= 0]

print("Total Invalid Amounts:", len(invalid_amounts))

# STEP 10: Check tax calculation
print("\nSTEP 10: Tax Calculation Check")

df["expected_tax"] = df["amount"] * df["tax_rate"] / 100

df["tax_difference"] = (
    df["tax_amount"] - df["expected_tax"]
).round(2)

tax_mismatches = df[df["tax_difference"].abs() > 0.01]

print("Total Tax Mismatches:", len(tax_mismatches))

# STEP 11: Final Summary
print("\n================================")
print("       QUALITY CHECK SUMMARY")
print("================================")

print("Total Invoices:", len(df))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Invoice IDs:", duplicate_ids)
print("Duplicate Records:", duplicate_records)
print("Invalid Amounts:", len(invalid_amounts))
print("Tax Mismatches:", len(tax_mismatches))

print("\nData Quality Check Completed!")
