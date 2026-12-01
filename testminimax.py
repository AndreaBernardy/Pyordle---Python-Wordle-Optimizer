from math_functions import pattern_probability
from word_data import VALID_GUESSES, VALID_SOLUTIONS
import sys
VALID_WORDS = VALID_GUESSES + VALID_SOLUTIONS

# PROOF THAT BEST FIRST MINIMAX WORD IS: SERAI

if __name__ =="__main__":
    print("Calculating...")
    minimum_maximum_guess = ""
    current_minimum_maximum = sys.float_info.max

    for guess in VALID_WORDS:
        prob_counter = pattern_probability(guess, VALID_WORDS)
        max_prob = prob_counter.most_common(1)[0][1]
        if max_prob < current_minimum_maximum:
            minimum_maximum_guess = guess
            current_minimum_maximum = max_prob
    print(minimum_maximum_guess)