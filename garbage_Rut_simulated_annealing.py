import random
import math

# Distance matrix between locations
locations = ['A', 'B', 'C', 'D']
distances = {
    ('A', 'B'): 2, ('A', 'C'): 5, ('A', 'D'): 7,
    ('B', 'A'): 2, ('B', 'C'): 4, ('B', 'D'): 3,
    ('C', 'A'): 5, ('C', 'B'): 4, ('C', 'D'): 8,
    ('D', 'A'): 7, ('D', 'B'): 3, ('D', 'C'): 8
}

def route_cost(route):
    cost = 0
    for i in range(len(route) - 1):
        cost += distances[(route[i], route[i+1])]
    cost += distances[(route[-1], route[0])]  # return to start
    return cost

def get_neighbors(route):
    neighbors = []
    for i in range(1, len(route)):
        for j in range(i+1, len(route)):
            neighbor = route[:]
            neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
            neighbors.append(neighbor)
    return neighbors

def simulated_annealing(T=100, alpha=0.9):
    current = locations[:]
    random.shuffle(current)
    current_cost = route_cost(current)

    while T > 1:
        neighbor = random.choice(get_neighbors(current))
        next_cost = route_cost(neighbor)
        delta = next_cost - current_cost

        if delta < 0 or random.random() < math.exp(-delta / T):
            current, current_cost = neighbor, next_cost

        T *= alpha

    return current, current_cost

print("Simulated Annealing:", simulated_annealing())
