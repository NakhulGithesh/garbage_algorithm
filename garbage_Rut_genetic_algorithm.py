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
def crossover(p1, p2):
    point = random.randint(1, len(p1) - 2)
    child = p1[:point]
    child += [c for c in p2 if c not in child]
    return child

def mutate(route):
    a, b = random.sample(range(len(route)), 2)
    route[a], route[b] = route[b], route[a]
    return route

def genetic_algorithm(pop_size=4, generations=50):
    population = [random.sample(locations, len(locations)) for _ in range(pop_size)]

    for _ in range(generations):
        population = sorted(population, key=route_cost)
        new_population = population[:2]  # elite selection

        while len(new_population) < pop_size:
            p1, p2 = random.sample(population[:3], 2)
            child = crossover(p1, p2)
            if random.random() < 0.3:
                child = mutate(child)
            new_population.append(child)

        population = new_population

    best = min(population, key=route_cost)
    return best, route_cost(best)

print("Genetic Algorithm:", genetic_algorithm())
