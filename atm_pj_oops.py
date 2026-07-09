#project:
#Implement an ATM program using object-oriented programming (OOP) concepts class object inheritance

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def check_balance(self):
        print("Current Balance:", self.balance)

class ATM(BankAccount):
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

account = ATM(10000)

account.check_balance()
account.deposit(5000)
account.check_balance()
account.withdraw(3000)
account.check_balance()
