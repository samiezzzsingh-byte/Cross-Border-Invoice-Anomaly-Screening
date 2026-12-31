invoices = [
    {"invoice_id": "INV1001", "vendor": "Siemens", "amount": 125000, "paid": True},
    {"invoice_id": "INV1002", "vendor": "Bosch", "amount": 180000, "paid": False},
    {"invoice_id": "INV1003", "vendor": "SAP", "amount": 75000, "paid": True},
    {"invoice_id": "INV1004", "vendor": "DHL", "amount": 150000, "paid": False}
]

print("High-value unpaid invoices:")

for invoice in invoices:
    if invoice["amount"] > 100000 and invoice["paid"] == False:
        print(invoice["invoice_id"], invoice["vendor"], invoice["amount"])