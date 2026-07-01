import random

lowest = 1
highest = 100
num = random.randint(lowest, highest)
running=True
print("-----WELCOME TO THE NUMBER GUESSING GAME-----")
guess= 0
while running:
    user = int(input(f"Guess a number between {lowest} to {highest}: "))
    if user<1:
        print("Enter a number above 1")
    elif user>100:
        print("Enter a number below 100")
    elif user > num:
        print("Enter a lower number")
    elif user < num:
        print("Enter a higher number")
    guess+=1
    if user==num:
        print("----CONGRATULATIONS----")
        print(f"You won the game in {guess} guesses")
        running=False