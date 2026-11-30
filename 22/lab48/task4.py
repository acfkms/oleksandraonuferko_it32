from task3 import ExpenseBook
from task1 import Money
import csv
expenses = []
with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        expenses.append(row)
book = ExpenseBook(expenses)
budget = float(input("Enter your monthly budget: "))
budget = Money(budget)
print("Total expenses:", book.total())
print("Monthly budget:", budget)
if book > budget:
    print("The budget has been exceeded.")
else:
    print("You are within your budget.")
