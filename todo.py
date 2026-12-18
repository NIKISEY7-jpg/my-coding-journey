tasks =[]

for i in range(3):
    task = input("enter a task: ")
    tasks.append(task)

print("your tasks: ")
for task in tasks:
    print("-", task)
    