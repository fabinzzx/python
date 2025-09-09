units=int(input("Enter number of units consumed:"))
if units<=100:
    bill=units*5
elif units<=300:
    bill=units*8
else:
    bill=units*10
print(f"Your electricity bill is ₹{bill}")