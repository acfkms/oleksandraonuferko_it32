import csv
from expense import Expense
from exporters import CsvExporter, JsonExporter, TxtExporter
name = input("Enter your name: ")
group = input("Enter your group: ")
expenses = []
with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        expenses.append(Expense.from_dict(row))
print(name + ", " + group)
exporters = [
    CsvExporter(),
    JsonExporter(),
    TxtExporter()
]
for exporter in exporters:
    path = exporter.target("report")
    exporter.export(expenses, path)
    print(f"Saved: {path} ({len(expenses)} records)")