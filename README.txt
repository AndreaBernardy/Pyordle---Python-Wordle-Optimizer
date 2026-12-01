Code written in March 2026 by Andrea Bernardy for
CS420 at Colorado State University taught by Professor Ewan Davies

Dependencies:
Colorama, numpy

Pyordle is a work-in-progress clone of hit game 'Wordle' by The New York Times featuring two separate modes of play. 
The 'Player' mode allows the user to play a traditional game of Wordle utilizing a limited set of words defined in word_data.py. 
Meanwhile the 'Computer' mode allows the user to select a number of iterations on which to compare solving heuristics on different statistical metrics.

Implemented solving heuristics:
    - Random heuristic selects a valid remaining guess uniformly at random.
    - The Minimax heuristic select a guess representing the best worst-case which is defined as the smallest amount of further available valid guesses after guessing.
    - The Entropy heuristic first assumes a uniform distribution across the remaining valid solutions and then selects the guess with the highest average information
    gain across all guesses. Average information gain is computed by utilizing Shannon's Entropy function on the probability of receiving each possible "pattern"
    of similarity to remaining valid solutions. 


Limitations / Future Improvements:

    - Performance-wise the minimax and entropy heuristics could be refined using a number of techniques to speed up simulation time. In particular, our entropy heuristic

Credits:

valid_solutions and valid_guesses datasets in word_data.py come from a dataset by Ewan Davies.

Entropy and minimax heuristics come from in class content and algorithms in Introduction to Algorithms by Cormen, Leiserson, Rivest, and Stein.

https://orenbell.com/finding-optimal-guesses-in-wordle-using-entropy/ was used for the purposes
of comparative analysis and ideation.

https://github.com/ao9000/wordle-solver provided a convenient solution to the 
overhead of using tuples and dictionaries in pattern comparisons. 
Instead, we may use a base-3 integer to store all patterns 
and provide cheap operations.

ChatGPT was used in the debugging process to find performance bottlenecks.