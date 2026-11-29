import csv
class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner name cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self.__balance = round(balance, 2)
    @property
    def balance(self):
        return self.__balance
    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Not enough money")
        self.__balance = round(self.__balance - amount, 2)
name = input("Enter your name: ")
budget = float(input("Enter monthly budget: "))
wallet = Wallet(name, budget)
with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for expense in reader:
        category = expense["category"]
        amount = float(expense["amount"])
        try:
            wallet.withdraw(amount)
            print(category, "-", amount)
        except ValueError:
            print("Not enough money for:", category)
            break
print("Owner:", wallet.owner)
print("Remaining balance:", wallet.balance)