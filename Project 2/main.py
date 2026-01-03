import random

# Random number between 1 and 100
n = random.randint(1, 100)

a = -1   # initial guess
guesses = 0   # counter for attempts

# Loop until user guesses correctly
while a != n:
    a = int(input("Guess the number: "))
    guesses += 1   # increment attempts

    if a > n:
        print("Lower number please")   # agar guess bada hai
    elif a < n:
        print("Higher number please")  # agar guess chhota hai
    else:
        print(f"You have guessed the number {n} correctly in {guesses} attempts")
