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

def local_beam_search(k=2):
    beam = [random.sample(locations, len(locations)) for _ in range(k)]
    
    for _ in range(100):  # max iterations
        all_neighbors = []
        for state in beam:
            all_neighbors.extend(get_neighbors(state))
        beam = sorted(all_neighbors, key=route_cost)[:k]

    best = min(beam, key=route_cost)
    return best, route_cost(best)

print("Local Beam Search:", local_beam_search())
