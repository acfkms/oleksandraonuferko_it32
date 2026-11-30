import csv
from datetime import datetime
from task1 import Money
class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses else []
    def __len__(self):
        return len(self.expenses)
    def __contains__(self, category):
        return any(item["category"] == category for item in self.expenses)
    def __iter__(self):
        return iter(self.expenses)
    def __getitem__(self, index):
        return self.expenses[index]
    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented

        return ExpenseBook(self.expenses + other.expenses)
    def total(self):
        amounts = [
            Money(float(item["amount"]))
            for item in self.expenses
        ]
        return sum(amounts, Money(0))
    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() > budget
    def __str__(self):
        return f"Expenses: {len(self)} | Total: {self.total()}"
first_half = []
second_half = []
with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        date = datetime.strptime(row["date"], "%Y-%m-%d")
        if date.day <= 15:
            first_half.append(row)
        else:
            second_half.append(row)
book1 = ExpenseBook(first_half)
book2 = ExpenseBook(second_half)
book = book1 + book2
print("First book:", book1)
print("Second book:", book2)
print("Combined book:", book)
print("Number of expenses:", len(book))
print("Food category exists:", "food" in book)
for expense in book:
    print(expense)
if len(book) > 0:
    print("First expense:", book[0])
