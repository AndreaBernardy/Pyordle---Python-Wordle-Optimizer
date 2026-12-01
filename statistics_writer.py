from colorama import Back, Style
import numpy
def print_heuristic_statistics(entropy_solutions, minimax_solutions, random_solutions, iterations):
    with open("statistics.txt", "w") as file:
        file.write(f"Entropy heuristic on {iterations} iterations: \n")
        file.write(get_solutions_statistics(entropy_solutions))
        file.write("\n")

        file.write(f"Minimax heuristic on {iterations} iterations:\n")
        file.write(get_solutions_statistics(minimax_solutions))
        file.write("\n")

        file.write(f"Random heuristic on {iterations} iterations:\n")
        file.write(get_solutions_statistics(random_solutions))
        file.write("\n")
    print("Data written to statistics.txt.")


def print_pattern(guess, pattern):
    colors = [Back.BLACK, Back.YELLOW, Back.GREEN]
    for i in range(len(pattern)):
        print(colors[pattern[i]], guess[i], Style.RESET_ALL, end="")
    print("")

def get_solutions_statistics(solutions):
    statistics_string = ""
    statistics_string += f"Average: {numpy.average(solutions)}\n"
    statistics_string += f"Maximum: {numpy.max(solutions)}\n"
    statistics_string += f"Median: {numpy.median(solutions)}\n"
    statistics_string += f"Std. Deviation: {numpy.std(solutions)}\n"
    statistics_string += f"90th percentile: {numpy.percentile(solutions, 90)}\n"
    
    return statistics_string