# Garbage Algorithm

A collection of Python implementations of heuristic optimization algorithms applied to the Traveling Salesman Problem (TSP).

## Description

This project contains implementations of various search and optimization algorithms to solve the Traveling Salesman Problem. Each algorithm attempts to find the shortest possible route that visits each location exactly once and returns to the starting point.

The algorithms are applied to a simple TSP instance with 4 locations (A, B, C, D) and predefined distance matrix.

## Algorithms Implemented

### 1. Hill Climbing
- File: `garbage_Rut_hill_climbing.py`
- Description: A greedy local search algorithm that starts with a random solution and iteratively moves to the best neighboring solution until no improvement is found.

### 2. Simulated Annealing
- File: `garbage_Rut_simulated_annealing.py`
- Description: A probabilistic technique that accepts worse solutions with a probability that decreases over time, allowing escape from local optima.

### 3. Local Beam Search
- File: `garbage_Rut_local_beam_search.py`
- Description: Maintains a fixed number (beam width) of best solutions and generates successors for all of them, keeping the best k successors.

### 4. Genetic Algorithm
- File: `garbage_Rut_genetic_algorithm.py`
- Description: A population-based evolutionary algorithm that uses selection, crossover, and mutation operators to evolve better solutions over generations.

## Requirements

- Python 3.x
- Standard library modules: `random`, `math`

## Installation

1. Clone or download the repository
2. Ensure Python 3.x is installed on your system

## Usage

Run each algorithm individually:

```bash
python garbage_Rut_hill_climbing.py
python garbage_Rut_simulated_annealing.py
python garbage_Rut_local_beam_search.py
python garbage_Rut_genetic_algorithm.py
```

Each script will output the best route found and its cost.

## Distance Matrix

All algorithms use the same distance matrix between locations A, B, C, D:

- A ↔ B: 2
- A ↔ C: 5
- A ↔ D: 7
- B ↔ C: 4
- B ↔ D: 3
- C ↔ D: 8

## Example Output

```
Hill Climbing: (['A', 'B', 'D', 'C'], 18)
Simulated Annealing: (['A', 'B', 'D', 'C'], 18)
Local Beam Search: (['A', 'B', 'D', 'C'], 18)
Genetic Algorithm: (['A', 'B', 'D', 'C'], 18)
```

*Note: Results may vary due to randomization in the algorithms.*
