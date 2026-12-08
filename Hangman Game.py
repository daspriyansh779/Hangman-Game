
import random


words = ["python", "computer", "program", "developer", "keyboard"]

secret_word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

while incorrect_guesses < max_attempts:
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect attempts:", incorrect_guesses)
    print("Remaining attempts:", max_attempts - incorrect_guesses)
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        print("The word was:", secret_word)
        break

    guess = input("\nGuess a letter: ").lower().strip()


    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter only one alphabet.")
        continue


    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

else:
    print("\nGame Over!")
    print("You have used all your attempts.")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
