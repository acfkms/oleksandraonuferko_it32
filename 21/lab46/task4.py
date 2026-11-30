class Expense:
    def __init__(self, amount):
        self.amount = amount
    def balance_change(self):
        return -self.amount
class Income:
    def __init__(self, amount):
        self.amount = amount
    def balance_change(self):
        return self.amount
class Transfer:
    def __init__(self, amount):
        self.amount = amount
    def balance_change(self):
        return 0
name = "Onuferko Oleksandra"
transactions = [
    Income(2000),
    Income(600),
    Expense(800),
    Expense(448),
    Transfer(500)
]
income = 0
expenses = 0
transfers = 0
balance = 0
for transaction in transactions:
    change = transaction.balance_change()
    balance += change
    if change > 0:
        income += change
    elif change < 0:
        expenses += change
    else:
        transfers += change
print(name)
print("Income:", format(income, ".2f"))
print("Expenses:", format(expenses, ".2f"))
print("Transfers:", format(transfers, ".2f"))
print("Balance:", format(balance, ".2f"))