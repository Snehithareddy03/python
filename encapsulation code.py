class Bankaccount:
    def __init__(self,balance):
        self.__balance = balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
        else:
            print("Insufficient balance")
    def get_balance(self):
        return self.__balance
        
acc1=Bankaccount(1000)
acc1.deposit(900)
acc1.withdraw(200)
print(acc1.get_balance())