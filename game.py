from pattern_matcher import check_guess, get_solution
from computer import get_random_guess, get_entropy_guess, get_minimax_guess
from statistics_writer import print_heuristic_statistics, print_pattern

ATTEMPTS = 6

def computer_game():
    entropy_solutions = []
    minimax_solutions = []
    random_solutions = []
    iterations = 0

    while True:
        try:
            iterations = int(input("How many heuristic testing iterations would you like to run? Please enter an integer."))
            break
        except ValueError:
            print("Invalid input")
            continue
    for iteration in range (iterations):
        print(f"Iteration: {iteration}")
        random_solutions.append(play_game(get_random_guess, True))
        entropy_solutions.append(play_game(get_entropy_guess, True))
        minimax_solutions.append(play_game(get_minimax_guess, True))
    print_heuristic_statistics(entropy_solutions, minimax_solutions, random_solutions, iterations)


def play_game(get_guess, display = False):
    remaining_attempts = ATTEMPTS
    guesses = dict()
    solution = get_solution()

    while remaining_attempts:
        if display:
            print(f"You have {remaining_attempts} guesses remaining.")
        guess = get_guess(guesses)
        remaining_attempts = remaining_attempts - 1
        check = check_guess(guess, solution)
        guesses[guess] = check
        if display:
            print_pattern(guess, check)
        if all(g == 2 for g in check):
            if display:
                print("Excellent!")
            return ATTEMPTS - remaining_attempts
    if display:
        print(f"Correct word was: {solution} ")
        print("Better luck next time!")
    return ATTEMPTS + 1