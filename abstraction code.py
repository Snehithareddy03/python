from abc import ABC,abstractmethod
class Account(ABC):
    def __init__(self,accno,owner,balance=0):
        self.accno = accno
        self.owner = owner
        self._balance = balance
    @abstractmethod
    def calculate_intrest(self):
        pass
    def withdraw(self,amount):
        if amount<=self._balance:
            self._balance-=amount
        else:
            print("insuffieiet amount")
    def deposit(self,amount):
        self._balance += amount
    def get_balance(self):
        return self._balance

class Savingsaccount(Account):
    def calculate_intrest(self):
        intrest = self._balance *0.05
        return intrest

class Fixedaccount(Account):
    def calculate_intrest(self):
        intrest = self._balance *0.08
        return intrest

c1=Savingsaccount(236,"snehi",1000)
c1.deposit(500)
print(c1.get_balance())
print(c1.calculate_intrest())
c2 = Fixedaccount(12398,"snehitha",1000)
print(c2.calculate_intrest())