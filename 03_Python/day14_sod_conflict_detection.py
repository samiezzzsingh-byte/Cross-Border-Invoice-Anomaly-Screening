
import pandas as pd

# STEP 1: Create synthetic employee activity data

employee_activities = pd.DataFrame([
    {
        "employee": "Rahul",
        "vendor_creation": 1,
        "invoice_approval": 1,
        "payment_processing": 1
    },
    {
        "employee": "Amit",
        "vendor_creation": 1,
        "invoice_approval": 0,
        "payment_processing": 0
    },
    {
        "employee": "Priya",
        "vendor_creation": 0,
        "invoice_approval": 1,
        "payment_processing": 0
    },
    {
        "employee": "Neha",
        "vendor_creation": 0,
        "invoice_approval": 0,
        "payment_processing": 1
    }
])

print("EMPLOYEE ACTIVITY DATA CREATED!")

print("\nEMPLOYEE ACTIVITIES:")
print(employee_activities)


# STEP 2: Detect segregation of duties conflicts

employee_activities["sod_conflict"] = employee_activities.apply(
    lambda row: (
        "Potential SoD Conflict"
        if (
            row["vendor_creation"] == 1
            and row["invoice_approval"] == 1
            and row["payment_processing"] == 1
        )
        else "No Conflict Detected"
    ),
    axis=1
)

print("\nSOD SCREENING RESULTS:")

print(employee_activities[
    ["employee", "sod_conflict"]
])


# STEP 3: Save SoD screening results

output_file = "02_Data/sod_conflict_results.csv"

employee_activities.to_csv(output_file, index=False)

print("\nSOD AUDIT RESULTS SAVED SUCCESSFULLY!")

print("File Location:", output_file)

# Generate audit summary

print("\nSOD AUDIT SUMMARY")

print("Total Employees Screened:", len(employee_activities))

print(
    "Potential Conflicts:",
    (employee_activities["sod_conflict"] == "Potential SoD Conflict").sum()
)

print(
    "No Conflicts Detected:",
    (employee_activities["sod_conflict"] == "No Conflict Detected").sum()
)
