class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show(self):
        print(self.name, "balance :", self.balance)

    acc1 = Bank("NIKHIL", 1000)
    acc2 = Bank("sakshi", 500)

    acc1.show()
    acc2.show()
