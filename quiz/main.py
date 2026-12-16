import random
number = random.randint(1,20)
print("welcome to number guessing game!")
print("guess a number between 1 and 20")
while True:
    guess = int(input("enter your guess:"))
    if guess < number:
        print("too low ! try agian.")
    elif guess > number:
        print("too high ! try agian.")
    else:
        print("congratulations ! you won.")
        break