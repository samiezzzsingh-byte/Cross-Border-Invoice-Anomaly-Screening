import pandas as pd

# Load the master audit findings
findings = pd.read_csv("02_Data/master_audit_findings.csv")

if findings.empty:
    raise ValueError("Master audit findings file is empty.")

# Display the first 5 findings
print("AUDIT FINDINGS SUMMARY")
print("----------------------")

print(findings.head())

# Count findings by audit control
control_summary = findings["control"].value_counts()

print("\nFINDINGS BY AUDIT CONTROL")
print("-------------------------")
print(control_summary)

# Count findings by vendor
vendor_summary = findings["vendor"].value_counts()

print("\nFINDINGS BY VENDOR")
print("------------------")
print(vendor_summary)

# Count findings by review status
status_summary = findings["review_status"].value_counts()

print("\nFINDINGS BY REVIEW STATUS")
print("-------------------------")
print(status_summary)
# Count findings by currency
currency_summary = findings["currency"].value_counts()

print("\nFINDINGS BY CURRENCY")
print("--------------------")
print(currency_summary)
# Count findings by risk level
risk_summary = findings["risk_level"].value_counts()

print("\nFINDINGS BY RISK LEVEL")
print("----------------------")
print(risk_summary)
# Overall audit summary
total_findings = len(findings)

pending_findings = (
    findings["review_status"] == "Pending Review"
).sum()

assigned_risk = (
    findings["risk_level"] != "Not Assigned"
).sum()

print("\nOVERALL AUDIT SUMMARY")
print("---------------------")
print("Total Findings:", total_findings)
print("Pending Review:", pending_findings)
print("Risk Levels Assigned:", assigned_risk)
print("Risk Levels Not Assigned:", total_findings - assigned_risk)
# Create overall summary table
summary_data = {
    "Metric": [
        "Total Findings",
        "Pending Review",
        "Risk Levels Assigned",
        "Risk Levels Not Assigned"
    ],
    "Value": [
        total_findings,
        pending_findings,
        assigned_risk,
        total_findings - assigned_risk
    ]
}

summary_df = pd.DataFrame(summary_data)

# Save summary report
summary_df.to_csv(
    "02_Data/audit_summary_report.csv",
    index=False
)

print("\nAUDIT SUMMARY REPORT SAVED SUCCESSFULLY!")
print("File: 02_Data/audit_summary_report.csv")
