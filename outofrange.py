try:
    numbers=[10,20,30,40]
    index=int(input("Enter index(0-3):"))
    print("Value at index:",numbers[index])
except IndexError:
    print("Error:Index is out of range!")
except ValueError:
    print("Error:Please enter a valid number")