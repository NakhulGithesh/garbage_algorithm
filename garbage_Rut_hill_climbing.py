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

def hill_climbing():
    current = locations[:]
    random.shuffle(current)
    current_cost = route_cost(current)
    
    while True:
        neighbors = get_neighbors(current)
        next_state = min(neighbors, key=route_cost)
        next_cost = route_cost(next_state)
        
        if next_cost < current_cost:
            current, current_cost = next_state, next_cost
        else:
            break
    return current, current_cost

print("Hill Climbing:", hill_climbing())
