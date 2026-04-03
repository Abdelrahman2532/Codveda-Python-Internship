
import random
secret_number = random.randrange(1,100)
attempts = 3
while attempts > 0:
    num1 = int(input("guess a number"))
    if num1 == secret_number:
        print("you guessed right")
        break
    elif num1 > secret_number:
        print("too high")
    elif num1 < secret_number:
        print("too low")
    attempts -= 1
if attempts == 0:
    print("GAME OVER")
    print("the number is "+str(secret_number))










