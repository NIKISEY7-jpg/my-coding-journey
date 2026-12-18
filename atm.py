class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("deposited:", amount)

    def withdraw(self, amount):
        self.balance = self.balance - amount
        print("withdrawn:", amount)

    def show(self):
        print(self.name, "balance :", self.balance)

acc1 = Bank("NIKHIL", 1000)
acc1.show()
acc1.deposit(500)
acc1.withdraw(200)
acc1.show()
