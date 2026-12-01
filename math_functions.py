from collections import Counter

from pattern_matcher import check_guess
import math


def get_entropy(guess, remaining_solutions):
    entropy = 0
    remaining = len(remaining_solutions)
    pattern_counter = [0] * 243 

    for solution in remaining_solutions:
        pattern = check_guess(guess, solution) 
        pattern_base3 = pattern[0] + pattern[1]*3 + pattern[2]*9 + pattern[3]*27 + pattern[4]*81

        pattern_counter[pattern_base3] = pattern_counter[pattern_base3] + 1

    for pattern_count in pattern_counter:
        if pattern_count == 0:
            continue
        prob = pattern_count / remaining
        entropy -= prob * math.log2(prob)

    return entropy


def pattern_probability(guess, remaining_solutions):
    pattern_counter = Counter()

    for solution in remaining_solutions:
        pattern = tuple(check_guess(guess, solution))
        pattern_counter[pattern] = pattern_counter[pattern] + 1
    return pattern_counter
    