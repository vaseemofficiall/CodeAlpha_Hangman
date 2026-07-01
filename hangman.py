"""
CodeAlpha Python Internship - Task 1: Hangman Game
Simple text-based Hangman with 5 predefined words and 6 max wrong guesses.
"""

import random

WORDS = ["python", "hangman", "internship", "developer", "keyboard"]
MAX_WRONG = 6


def display_progress(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_hangman():
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("=" * 40)
    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters. You have {MAX_WRONG} wrong guesses allowed.")
    print("=" * 40)

    while wrong_guesses < MAX_WRONG:
        print("\n" + display_progress(word, guessed_letters))
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG}")

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            if all(letter in guessed_letters for letter in word):
                print("\n" + display_progress(word, guessed_letters))
                print(f"Congratulations! You guessed the word: {word}")
                return
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(f"\nGame over! You've used all {MAX_WRONG} wrong guesses.")
    print(f"The word was: {word}")


if __name__ == "__main__":
    play_again = "y"
    while play_again == "y":
        play_hangman()
        play_again = input("\nPlay again? (y/n): ").lower().strip()
    print("Thanks for playing!")
