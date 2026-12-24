#Write a Python program to create a BankAccount class that takes the account holder's name and balance as user input. Use encapsulation to keep the balance private. Allow the user to deposit and withdraw money, then display the remaining balance.
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid withdrawal amount")

    def display(self):
        print("Name:", self.name)
        print("Balance:", self.__balance)


name = input("Enter name: ")
balance = float(input("Enter balance: "))

obj = BankAccount(name, balance)

amount = float(input("Enter deposit amount: "))
obj.deposit(amount)

amount = float(input("Enter withdrawal amount: "))
obj.withdraw(amount)

obj.display()