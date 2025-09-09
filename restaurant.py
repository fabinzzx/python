bill=float(input("Enter your total bill amount:"))
if bill >= 1000:
    discount=bill*.15
    final_bill=bill-discount
    print(f"You got 15% discount. Your final bill is ₹{final_bill}")
else:
    print(f"No discount applied.Your bill is ₹{bill}")

    