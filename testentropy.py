from word_data import VALID_GUESSES, VALID_SOLUTIONS
VALID_WORDS = VALID_GUESSES + VALID_SOLUTIONS
from math_functions import get_entropy
# PROOF THAT HIGHEST ENTROPY FIRST WORD IS: TARES
if __name__ =="__main__":
    print("Calculating...")
    max_entropy_guess = ""
    current_entropy = 0

    for guess in VALID_WORDS:
        guess_entropy = get_entropy(guess, VALID_WORDS)
        if guess_entropy > current_entropy:
            max_entropy_guess = guess
            current_entropy = guess_entropy
    print(max_entropy_guess)