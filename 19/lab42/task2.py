class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner name cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self.__balance = round(balance, 2)
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.__balance:
            raise ValueError("Not enough money")
        self.__balance -= amount
name = input("Enter your name: ")
balance = float(input("Enter starting balance: "))
wallet = Wallet(name, balance)
wallet.deposit(200)
wallet.withdraw(100)
print("Owner:", wallet.owner)
try:
    print(wallet.__balance)
except AttributeError as error:
    print("Error:", error)
print("Private balance:", wallet._Wallet__balance)