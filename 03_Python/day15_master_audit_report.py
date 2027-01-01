
import pandas as pd

from pathlib import Path

# STEP 1: Create an empty findings list

findings = []

data_folder = str(Path(__file__).resolve().parent.parent / "02_Data")


# STEP 2: R1 - Exact and Business Duplicate Detection


df = pd.read_csv(
    data_folder + "/business_duplicate_results.csv"
)
df = df.drop_duplicates()

for _, row in df.iterrows():

    findings.append({
        "control": "R1 - Duplicate Detection",
        "reference": row["invoice_id"],
        "vendor": row["vendor"],
        "description": "Potential duplicate based on invoice business details",
        "amount": row["amount"],
        "currency": row["currency"],
        "risk_level": "Not Assigned",
        "review_status": "Pending Review"
    })



# STEP 3: R2 - Near Duplicate Detection

df = pd.read_csv(
    data_folder + "/near_duplicate_results.csv"
)

for _, row in df.iterrows():

    findings.append({
        "control": "R2 - Near Duplicate Detection",
        "reference": str(row["invoice_id_1"]) + " / " + str(row["invoice_id_2"]),
        "vendor": row["vendor"],
        "description": "Potential near-duplicate pair; amount difference: " + str(row["amount_difference"]),
        "amount": row["amount_1"],
        "currency": row["currency"],
        "risk_level": row["risk_level"],
        "review_status": "Pending Review"
    })


# STEP 4: R3 - Invoice Splitting Detection

df = pd.read_csv(
    data_folder + "/invoice_splitting_final_results.csv"
)

for _, row in df.iterrows():

    findings.append({
        "control": "R3 - Invoice Splitting",
        "reference": row["invoice_ids"],
        "vendor": row["vendor"],
        "description": str(row["invoice_count"]) + " invoices in a 7-day review window",
        "amount": row["total_amount"],
        "currency": row["currency"],
        "risk_level": "Not Assigned",
        "review_status": "Pending Review"
    })


# STEP 5: R6 - Tax Mismatch Detection

df = pd.read_csv(
    data_folder + "/tax_mismatch_test_results.csv"
)

for _, row in df.iterrows():

    findings.append({
        "control": "R6 - Tax Mismatch",
        "reference": row["invoice_id"],
        "vendor": row["vendor"],
        "description": "Tax difference: " + str(row["tax_difference"]),
        "amount": row["amount"],
        "currency": row["currency"],
        "risk_level": row["risk_level"],
        "review_status": "Pending Review"
    })


# STEP 6: R8 - FX Deviation Detection

df = pd.read_csv(
    data_folder + "/fx_deviation_results.csv"
)

df = df[df["fx_status"] == "Potential FX Deviation"]

for _, row in df.iterrows():

    findings.append({
        "control": "R8 - FX Deviation",
        "reference": row["invoice_id"],
        "vendor": row["vendor"],
        "description": "FX deviation: " + str(row["deviation_percentage"]) + "%",
        "amount": row["amount"],
        "currency": row["currency"],
        "risk_level": "Not Assigned",
        "review_status": "Pending Review"
    })


# STEP 7: R9 - Financial Year-End Cut-off

df = pd.read_csv(
    data_folder + "/cutoff_detection_results.csv"
)

df = df[df["cutoff_status"] == "Potential Cut-off Issue"]

for _, row in df.iterrows():

    findings.append({
        "control": "R9 - Financial Year-End Cut-off",
        "reference": row["invoice_id"],
        "vendor": row["vendor"],
        "description": "Invoice FY " + str(row["invoice_financial_year"]) +
                       " but recorded in FY " + str(row["recording_financial_year"]),
        "amount": row["amount"],
        "currency": "Not Available",
        "risk_level": "Not Assigned",
        "review_status": "Pending Review"
    })


# STEP 8: R11 - Segregation of Duties

df = pd.read_csv(
    data_folder + "/sod_conflict_results.csv"
)

df = df[df["sod_conflict"] == "Potential SoD Conflict"]

for _, row in df.iterrows():

    findings.append({
        "control": "R11 - Segregation of Duties",
        "reference": row["employee"],
        "vendor": "Not Applicable",
        "description": "Employee performs vendor creation, invoice approval and payment processing",
        "amount": None,
        "currency": "Not Applicable",
        "risk_level": "Not Assigned",
        "review_status": "Pending Review"
    })


# STEP 9: Create the master audit report

if not findings:
    raise ValueError("No audit findings were generated. Check the input CSV files.")

master_report = pd.DataFrame(findings)

output_file = data_folder + "/master_audit_findings.csv"

master_report.to_csv(output_file, index=False)


# STEP 10: Display the report

print("\n==========================================")
print("       MASTER AUDIT FINDINGS REPORT")
print("==========================================")

print("\nTotal Potential Findings:", len(master_report))

print("\nFindings by Audit Control:")

print(master_report["control"].value_counts())

print("\nMASTER AUDIT FINDINGS:")

print(master_report.to_string(index=False))

print("\nMASTER AUDIT REPORT SAVED SUCCESSFULLY!")

print("File Location:", output_file)


