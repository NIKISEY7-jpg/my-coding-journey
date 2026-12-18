contacts = {
    "abhi": 1234567890,
    "tarique": 9876543210,
}

name = input("enter name: ")

if name in contacts:
    print("number:", contacts[name])
else:
    print("contact not found")