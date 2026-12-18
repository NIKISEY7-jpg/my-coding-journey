import random

secret = random.randint(1,10)
guess = int(input("guess a number 1 to 10: "))

if guess == secret:
    print("correct! you win")
else:
    print("wrong. secret was", secret)

    