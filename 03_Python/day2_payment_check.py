net_amount = 85000
tax_amount = 15300
amount_paid = 100300

total_invoice = net_amount + tax_amount

print("total_invoice:", total_invoice)

if total_invoice == amount_paid:
    print("payment correct")
else:
    print("payment mismatch")

    amount_paid = 95000