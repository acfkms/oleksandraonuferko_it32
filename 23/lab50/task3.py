import csv
from expense import Expense
from exporters import Exporter, HtmlExporter
class IncompleteHtmlExporter(Exporter):
    def extension(self):
        return "html"
try:
    exporter = IncompleteHtmlExporter()
except TypeError as error:
    print("Error:", error)
expenses = []
with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        expenses.append(Expense.from_dict(row))
exporter = HtmlExporter()
path = exporter.target("report")
exporter.export(expenses, path)
print(f"Saved: {path} ({len(expenses)} records)")