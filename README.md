# Pyordle

A work-in-progress Python clone of *Wordle* (by The New York Times) featuring a benchmarking mode for comparing Wordle-solving heuristics.

Written in March 2026 by Andrea Bernardy for CS420 at Colorado State University (taught by Professor Ewan Davies).

## Modes of Play

* **Player Mode:** Play a traditional game of Wordle using the word lists defined in `word_data.py`.
* **Computer Mode:** Run a configurable number of simulated games to benchmark and compare solving heuristics across statistical metrics.

## Getting Started

### Prerequisites

* Python 3.x
* `colorama`
* `numpy`

### Installation & Usage

1. Install the required dependencies:
   ```bash
   pip install colorama numpy
   ```

## Implemented Solving Heuristics

- **Random:** Selects a valid remaining guess uniformly at random.
- **Minimax:** Selects a guess representing the best worst-case, defined as the smallest number of remaining valid guesses after guessing.
- **Entropy:** Assumes a uniform distribution across the remaining valid solutions and selects the guess with the highest average information gain. Average information gain is computed using Shannon's entropy on the probability of receiving each possible feedback pattern.

## Limitations & Future Improvements

- **Performance:** The minimax and entropy heuristics could be refined using several techniques to speed up simulation time. In particular, the entropy heuristic could precompute the choice maximizing entropy for every pattern of the hardcoded opening guess, significantly reducing simulation time by eliminating recomputation of the largest search space on every run. Furthermore, simulations could be parallelized across processes to run many games concurrently and return total guesses per process to accurately compute statistical metrics.
- **Player Baseline:** While the random heuristic is intended as a control against the average guess of a typical player, human players are unlikely to guess uniformly at random across all words since some are more archaic than others. This could be mitigated by using a dataset of the most commonly used words in modern writing to build a weighted probability distribution over word choices.

## Credits

- `VALID_SOLUTIONS` and `VALID_GUESSES` datasets in `word_data.py` come from a dataset by Professor Ewan Davies.
- Entropy and minimax heuristics come from in-class content and *Introduction to Algorithms* by Cormen, Leiserson, Rivest, and Stein.
- [Finding Optimal Guesses in Wordle Using Entropy](https://orenbell.com/finding-optimal-guesses-in-wordle-using-entropy/) was used for comparative analysis and ideation.
- [ao9000/wordle-solver](https://github.com/ao9000/wordle-solver) provided a convenient solution to the overhead of using tuples and dictionaries in pattern comparisons by storing patterns as base-3 integers for cheaper operations.
- ChatGPT was used in the debugging process to find performance bottlenecks.
