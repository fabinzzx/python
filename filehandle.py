try:
    filename=input("Enter file name:")
    with open(filename,"r")as file:
        content=file.read()
        print("File Content:\n",content)
except FileNotFoundError:
    print("Error:File not found!")
except PermissionError:
    print("Error:You dont have permission to read this file")