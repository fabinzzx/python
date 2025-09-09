try:
    num1=int(input("Enter numerator:"))
    num2=int(input("Enter denominator"))
    result=num1/num2
    print("Result:",result)
except ZeroDivisionError:
    print("Error:Cant divide by zero!")
except ValueError:
    print("Error plese enter valid integers!")