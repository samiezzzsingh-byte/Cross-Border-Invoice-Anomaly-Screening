import pandas as pd

print("Pandas version:", pd.__version__)

import pandas as pd

data = {
    "invoice_id": ["INV1001", "INV1002", "INV1003"],
    "vendor": ["Siemens", "Bosch", "SAP"],
    "amount": [125000, 180000, 75000],
    "currency": ["INR", "EUR", "INR"]
}

df = pd.DataFrame(data)

print(df)

import pandas as pd

data = {
    "invoice_id": ["INV1001", "INV1002", "INV1003", "INV1004"],
    "vendor": ["Siemens", "Bosch", "SAP", "DHL"],
    "amount": [125000, 180000, 75000, 150000],
    "currency": ["INR", "EUR", "INR", "EUR"],
    "paid": [True, False, True, False]
}

df = pd.DataFrame(data)

print(df)

print("Total invoices:", len(df))

print("Average invoice amount:", df["amount"].mean())

print("Highest invoice amount:", df["amount"].max())

print("Total invoice amount:", df["amount"].sum())

high_value_invoices = df[df["amount"] > 100000]

print("High-value invoices:")
print(high_value_invoices)

unpaid_high_value = df[
    (df["amount"] > 100000) &
    (df["paid"] == False)
]

print("Unpaid high-value invoices:")
print(unpaid_high_value)

sorted_invoices = df.sort_values(
    by="amount",
    ascending=False
)

print("Invoices sorted from highest to lowest:")
print(sorted_invoices)