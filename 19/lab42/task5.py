class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
    def __del__(self):
        print("Wallet of", self.owner, "deleted")
name = input("Enter your name: ")
wallet = Wallet(name, 1500)
print("Wallet created")
del wallet
print("First wallet deleted")
wallet = Wallet(name, 2000)
other = wallet
del wallet
print("One reference deleted")
del other
print("All references deleted")
wallet = Wallet(name, 500)
print("Program finished")