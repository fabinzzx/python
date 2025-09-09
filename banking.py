class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner=owner
        self.__balance=balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"Deposited: {amount}, New Balance: {self.__balance}")
        else:
            print("Deposited amount must be positive")
    def withdraw(self, amount):
        if 0<amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdrew:{amount},Remaining Balance: {self.__balance}")
        else:
            print("Invalid withdrawal amount")
    def get_balance(self):
        return self.__balance
    
acc=BankAccount("Joseph",1000)
acc.deposit(500)
acc.withdraw(300)
print("Final Balance:",acc.get_balance())
