import random

x = random.randint(1, 100)
# print(x)
guess = x + 1
tries = 0

print("you should try to guess a number that is between 1 and 100.")
while(guess != x):
  guess = int(input("Enter your guess: "))
  tries += 1
  if guess > x:
    print("the number is lower.")
  elif guess < x:
    print("the number is higher.")

print(f"you guessed the number right and that in {tries} tries.")