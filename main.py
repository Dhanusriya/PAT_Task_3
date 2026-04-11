# Q1 - Guess the number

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

#----------------------------------------------------------------------------------------------------------------------

# Q2 - Word Scramble

# the list of words are in list variable

words = ['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']

# starts from first word
index = 0

print("Let's start - Word Scramble Game!")

while True:
    original_word = words[index]

    # scramble (reverse)
    scrambled_word = ""
    # checks the length and jumbles the word from reverse
    for i in range(len(original_word)-1, -1, -1):
        scrambled_word = scrambled_word + original_word[i]

    print("Here's the Scrambled word:", scrambled_word)

    # guessing the word
    while True:
        guessing_word = input("Enter your guess for the word: ")

        if guessing_word == original_word:
            print("Wow! You're right!")
            break
        else:
            print("Oops,please try again!")

    # next word
    index = index + 1

    # if all words finished, start again
    if index == len(words):
        index = 0

    # ask to play again
    play_again = input("Want to Play again? (y/n): ")

    if play_again == "y":
        continue
    else:
        print("Thanks for your time!")
        break