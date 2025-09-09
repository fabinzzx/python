age=int(input("Enter your age:"))
if age<18:
    print("Sorry, you are not eligible for gym membership")
elif age<=40:
    print("Your membership cost is ₹800 per month")
else:
    print("Your membership cost is ₹600 per month")