class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner name cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self.balance = round(balance, 2)
name = input("Enter your name: ")
balance = float(input("Enter starting balance: "))
wallet = Wallet(name, balance)
print("Wallet created successfully")
print("Owner:", wallet.owner)
print("Balance:", wallet.balance)
try:
    Wallet("", 100)
except ValueError as error:
    print("Error:", error)
try:
    Wallet(name, -100)
except ValueError as error:
    print("Error:", error)