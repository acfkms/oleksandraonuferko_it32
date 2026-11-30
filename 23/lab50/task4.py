import csv
import sys
from expense import Expense
from exporters import CsvExporter, JsonExporter, TxtExporter, HtmlExporter
exporters = {
    "csv": CsvExporter(),
    "json": JsonExporter(),
    "txt": TxtExporter(),
    "html": HtmlExporter()
}
if len(sys.argv) < 2 or sys.argv[1] not in exporters:
    print("Available formats: csv, json, txt, html")
    sys.exit(2)
expenses = []
with open("data/expenses.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file, delimiter=";")
    for row in reader:
        expenses.append(Expense.from_dict(row))
exporter = exporters[sys.argv[1]]
path = exporter.target("report")
exporter.export(expenses, path)
print(f"Saved: {path} ({len(expenses)} records)")