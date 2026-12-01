import re
from word_data import VALID_GUESSES, VALID_SOLUTIONS

VALID_WORDS = VALID_GUESSES + VALID_SOLUTIONS

def get_player_guess(guesses):
    while True:
        guess = input("Enter a 5-letter word for your guess.")
        if guess in guesses:
            print("That word has already been guessed, please enter a new guess.")
            continue
        if re.fullmatch(r'[a-zA-Z]{5}', guess) and guess in VALID_WORDS:
            return guess
        print("Please enter a valid 5-letter word.")