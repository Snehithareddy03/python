class Bankaccount:
    def __init__(self,account_number,owner,balance=0):
        self.account_number = account_number
        self.owner = owner
        self._balance=balance
    def deposit(self,amount):
        self._balance +=amount
    def withdraw(self,amount):
        if amount <= self._balance:
            self._balance-=amount
        else:
            print("Insufficient balance")
    def get_balance(self):
        return self._balance
class Savingsaccount(Bankaccount):
    def __init__(self,account_number,owner,balance=0,intrest_rate=0.05):
        super().__init__(account_number,owner,balance)
        self.intrest_rate=intrest_rate
    def addintrest(self):
        intrest = self._balance * self.intrest_rate
        self._balance+=intrest
        print(intrest)
s1 =Savingsaccount(9876543,"snehitha",1000)
s1.withdraw(200)
s1.deposit(1000)
print(s1.get_balance())
s1.addintrest()