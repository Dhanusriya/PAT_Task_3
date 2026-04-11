import random

print("Let's start - Guess the Number Game!")

while True:
    # Generate random number
    random_guess_value = random.randint(1, 50)

    # Guessing the number loop
    while True:
        guess = int(input("Enter your guess value: "))

        if guess > random_guess_value:
            print("Oops, Your guess value is high! Please try again!")
        elif guess < random_guess_value:
            print("Oops, Your guess value is low! Please try again.")
        else:
            print("Hurayyyy! You nailed it.")
            break

    # User input to continue the game
    choice = input("Do you want to play again? (y/n): ")

    if choice == "y":
        continue
    else:
        print("Thanks for playing!")
        break