invoices = [
    {
        "invoice_id": "INV1001",
        "vendor": "Siemens",
        "amount": 125000,
        "currency": "INR",
        "paid": True
    },
    {
        "invoice_id": "INV1002",
        "vendor": "Bosch",
        "amount": 180000,
        "currency": "EUR",
        "paid": False
    },
    {
        "invoice_id": "INV1003",
        "vendor": "SAP",
        "amount": 75000,
        "currency": "INR",
        "paid": True
    }
]

for invoice in invoices:
    print(invoice["invoice_id"], invoice["vendor"], invoice["amount"])

    print("Unpaid invoices:")

for invoice in invoices:
    if invoice["paid"] == False:
        print(invoice["invoice_id"], invoice["vendor"])