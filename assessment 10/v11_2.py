class BankAcount :
    def __init__(self , balance=0):
        self.balance=balance
    def deposite(self,amount):
        self.balance += amount
        print("Balance:",self.balance)
    def withdraw(self , amount):
        if amount <= amount:
            self.balance -= amount
            print("Balance:",self.balance)
        else:
            print("Insufficient balance")

acc = BankAcount(1000)
acc.deposite(500)
acc.withdraw(300)        