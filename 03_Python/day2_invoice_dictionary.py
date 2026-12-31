invoice = {
    "invoice_id": "INV1001",
    "vendor": "Siemens",
    "amount": 125000,
    "Currency": "INR",
    "Paid": "True",
}
print(invoice)

print(invoice["invoice_id"])
print(invoice["vendor"])
print(invoice["amount"])
print(invoice["Currency"])
print(invoice["Paid"])

invoice = {
    "invoice_id": "INV1002",
    "vendor": "Bosch",
    "amount": 180000,
    "currency": "EUR",
    "paid": False
}

print(invoice)

print(invoice["invoice_id"])
print(invoice["vendor"])
print(invoice["amount"])
print(invoice["currency"])
print(invoice["paid"])