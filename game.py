import random

secret = random.randint(1,10)

for chance in range(1,4):
    guess = int(input("guess a number 1 to 10: "))
    if guess == secret:
        print ("correct! you win")
        break
    else:
        print("wrong,try again")
else:
    print("gameover.secret was",secret)
    