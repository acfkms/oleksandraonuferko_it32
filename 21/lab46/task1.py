import csv
import json        
date = "03.03"
class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = line.strip().split(";")
        return cls(date, category, float(amount), comment)
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["date"],
            data["category"],
            float(data["amount"]),
            data.get("comment", "")
        )
    @classmethod
    def from_input(cls):
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))
        comment = input("Enter comment: ")
        return cls(date, category, amount, comment)
csv_expenses = []
with open("data/expenses.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")
    next(reader, None)
    for row in reader:
        if len(row) == 4:
            csv_expenses.append(
                Expense.from_csv_line(";".join(row))
            )
json_expenses = []
with open("data/expenses.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    for item in data:
        json_expenses.append(Expense.from_dict(item))
print("CSV expenses:", len(csv_expenses))
print("JSON expenses:", len(json_expenses))
if csv_expenses:
    print(csv_expenses[0].category, csv_expenses[0].amount)
if json_expenses:
    print(json_expenses[0].category, json_expenses[0].amount)