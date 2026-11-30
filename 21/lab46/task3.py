class Expense:
    currency = "UAH"
    count = 0
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = amount
        self.comment = comment
        Expense.count += 1
    @classmethod
    def set_currency(cls, code):
        cls.currency = code
    def describe(self):
        return self.category + ": " + str(self.amount) + " " + self.currency
expense1 = Expense("2026-03-03", "Food", 500)
expense2 = Expense("2026-06-22", "Transport", 200)
expense3 = Expense("2026-06-27", "Internet", 300)
print(expense1.describe())
print(expense2.describe())
print(expense3.describe())
print("Created objects:", Expense.count)
Expense.set_currency("USD")
print("\nNew currency:")
print(expense1.describe())
print(expense2.describe())
print(expense3.describe())