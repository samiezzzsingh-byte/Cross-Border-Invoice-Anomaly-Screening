def check_tax(net_amount, tax_amount, tax_rate):

    expected_tax = net_amount * tax_rate / 100
    difference = expected_tax - tax_amount

    if difference == 0:
        return "Tax Correct"
    else:
        return "Tax Mismatch"


invoices = [
    {"invoice_id": "INV1001", "net_amount": 100000, "tax_amount": 18000},
    {"invoice_id": "INV1002", "net_amount": 200000, "tax_amount": 30000},
    {"invoice_id": "INV1003", "net_amount": 50000, "tax_amount": 9000},
    {"invoice_id": "INV1004", "net_amount": 150000, "tax_amount": 20000}
]

for invoice in invoices:

    result = check_tax(
        invoice["net_amount"],
        invoice["tax_amount"],
        18
    )

    print(invoice["invoice_id"], result)

def check_tax(net_amount, tax_amount, tax_rate):

    expected_tax = net_amount * tax_rate / 100
    difference = expected_tax - tax_amount

    if difference == 0:
        return "Tax Correct"

    else:
        return f"Tax Mismatch: Difference = {difference}"