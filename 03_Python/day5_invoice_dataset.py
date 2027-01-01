import pandas as pd
import random
from datetime import datetime, timedelta

vendors = [
    "Siemens",
    "Bosch",
    "SAP",
    "DHL",
    "Tata Consultancy Services",
    "Infosys",
    "Wipro",
    "Accenture",
    "Capgemini",
    "HCL Technologies"
]

invoice_records = []

for number in range(2001, 2501):

    invoice_id = f"INV{number}"

    vendor = random.choice(vendors)

    amount = random.randint(10000, 500000)

    # ADD CALCULATIONS HERE
    tax_rate = 18
    tax_amount = amount * tax_rate / 100
    gross_amount = amount + tax_amount
    payment_status = random.choice(["Paid", "Unpaid", "Pending"])

    currency = random.choice(["INR", "EUR"])

    invoice_date = datetime.now() - timedelta(
        days=random.randint(1, 365)
    )

    invoice_records.append({
        "invoice_id": invoice_id,
        "vendor": vendor,
        "amount": amount,
        "currency": currency,
        "invoice_date": invoice_date.strftime("%Y-%m-%d"),
       "tax_rate": tax_rate,
"tax_amount": tax_amount,
"gross_amount": gross_amount,
"payment_status": payment_status
    })

print("Total invoices generated:", len(invoice_records))
# Convert invoice records into a Pandas DataFrame

df = pd.DataFrame(invoice_records)

print("\nInvoice Dataset:")
print(df.head())

# Check dataset size

print("\nDataset Shape:", df.shape)

print("\nColumn Names:", df.columns.tolist())

for invoice in invoice_records[:5]:
    print(invoice)

tax_rate = 18

tax_amount = amount * tax_rate / 100

gross_amount = amount + tax_amount

df.to_csv(
    "invoice_dataset.csv",
    index=False
)

print("Invoice dataset successfully saved!")



