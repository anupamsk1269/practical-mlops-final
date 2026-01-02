import random

def generate_cities(n):
    """Generates a list of n cities with (x, y) coordinates."""
    return [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]

def calculate_distance(city1, city2):
    """Euclidean distance between two cities."""
    return ((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)**0.5

def solve_tsp(cities):
    """A greedy algorithm to solve TSP."""
    unvisited = cities[:]
    current_city = unvisited.pop(0)
    route = [current_city]
    total_distance = 0
    
    while unvisited:
        next_city = min(unvisited, key=lambda city: calculate_distance(current_city, city))
        unvisited.remove(next_city)
        total_distance += calculate_distance(current_city, next_city)
        route.append(next_city)
        current_city = next_city
        
    return route, total_distance