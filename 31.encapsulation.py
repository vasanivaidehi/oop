class account:
    def __init__(self,initial_balance):
        self.__balance=initial_balance
    
    def getbalance(self):
        return self.__balance
    
    def deposit(self,amount):
        self.__balance=self.__balance+amount
        return f"your new balance is {self.__balance}"
    
    def withdraw(self,amount):
        self.__balance=self.__balance-amount
        return "please collect the cash"
    
ac=account(5000)
print(ac.getbalance())
print(ac.deposit(4000))
print(ac.getbalance())
print(ac.withdraw(2000))
print(ac.getbalance())