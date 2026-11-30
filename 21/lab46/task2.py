from datetime import datetime
class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
    @staticmethod
    def is_valid_amount(value):
        try:
            return float(value) > 0
        except ValueError:
            return False
print(Expense.is_valid_date("2026-03-03"))
print(Expense.is_valid_date("2026-06-22"))
print(Expense.is_valid_amount("85.50"))
print(Expense.is_valid_amount("-20"))
expense = Expense.from_csv_line(
    "2026-06-22;food;85.50;lunch"
)
if expense:
    print(expense.category, expense.amount)
bad_expense = Expense.from_csv_line(
    "2026-03-03;food;85.50;lunch"
)