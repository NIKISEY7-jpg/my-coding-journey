expenses = []

for i in range(3):
    amount = int(input("enter expense: "))
    expenses.append(amount)

total = sum(expenses)
print("total spent:", total)
print("average :", total / 3)
