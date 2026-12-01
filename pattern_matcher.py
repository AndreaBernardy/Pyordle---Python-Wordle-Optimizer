from word_data import VALID_SOLUTIONS, VALID_GUESSES
import random

VALID_WORDS = VALID_GUESSES + VALID_SOLUTIONS

def check_guess(guess, solution):
    pattern = [0,0,0,0,0]
    letters = {}
    for letter in solution:
        letters[letter] = letters.get(letter, 0) + 1

    for i in range(len(solution)):
        if guess[i] == solution[i]:
            pattern[i] = 2
            letters[guess[i]] -= 1
    for j in range(len(pattern)):
        if pattern[j] != 2 and letters.get(guess[j], 0) > 0:
            pattern[j] = 1
            letters[guess[j]] -= 1
    return pattern


def get_solution():
    return random.choice(VALID_SOLUTIONS)

def get_remaining_guesses(guesses): 
    remaining_guesses = [] 
    for potential_guess in VALID_WORDS: 
        if all(check_guess(guess, potential_guess) == pattern for guess, pattern in guesses.items()): 
            remaining_guesses.append(potential_guess) 
    return remaining_guesses