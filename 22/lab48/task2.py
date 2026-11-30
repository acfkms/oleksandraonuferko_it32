import csv
from task1 import Money
items = []
with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        items.append(Money(float(row["amount"])))
sorted_items = sorted(items)
print("Sorted expenses:")
for item in sorted_items:
    print(item)
total = sum(items, Money(0))
print("Total:", total)
try:
    print(Money(10) + 5)
except TypeError as error:
    print("Error:", error)
