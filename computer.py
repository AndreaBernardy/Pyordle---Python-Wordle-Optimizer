from word_data import VALID_GUESSES, VALID_SOLUTIONS
from pattern_matcher import check_guess, get_remaining_guesses
from math_functions import get_entropy
import random
import sys

VALID_WORDS = VALID_GUESSES + VALID_SOLUTIONS

def get_entropy_guess(guesses):
    max_entropy_guess = ""
    current_entropy = -1

    if len(guesses) == 0:
        return "tares"
    
    remaining_guesses = get_remaining_guesses(guesses)

    if len(remaining_guesses) <= 2:
        return remaining_guesses[0]

    # Starting with remaining guesses allows us to find then most likely entropy-reducing choices while still leaving the possibility of available choices in
    # valid words which are negligible due to early pruning.
    for guess in remaining_guesses + VALID_WORDS:
        if guess in guesses:
            continue
        guess_entropy = get_entropy(guess, remaining_guesses)
        if guess_entropy > current_entropy:
            max_entropy_guess = guess
            current_entropy = guess_entropy
    return max_entropy_guess



def get_minimax_guess(guesses):
    minimum_maximum_guess = ""
    current_minimum_maximum = sys.float_info.max
    
    if len(guesses) == 0:
        return "Serai"
    
    remaining_guesses = get_remaining_guesses(guesses)
    if len(remaining_guesses) == 1:
        return remaining_guesses[0]

    for guess in VALID_WORDS:
        if guess in guesses:
            continue

        pattern_counter = [0] * 243
        current_maximum = 0

        for solution in remaining_guesses:
            pattern = check_guess(guess, solution)
            pattern_base3 = 0
            # while we could utilize a sum here, hardcoding the pattern accesses allows us to forego a generator expression.
            pattern_base3 = pattern[0] + pattern[1]*3 + pattern[2]*9 + pattern[3]*27 + pattern[4]*81

            pattern_counter[pattern_base3] = pattern_counter[pattern_base3] + 1
            current_maximum = max(pattern_counter[pattern_base3],current_maximum)

            if current_maximum >= current_minimum_maximum:
                break

        if current_maximum < current_minimum_maximum:
            minimum_maximum_guess = guess
            current_minimum_maximum = current_maximum

    return minimum_maximum_guess

def get_random_guess(guesses):
    return random.choice(get_remaining_guesses(guesses))