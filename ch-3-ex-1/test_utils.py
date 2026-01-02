from utils import generate_cities, calculate_distance, solve_tsp

def test_generate_cities():
    """Verify that the correct number of cities are created."""
    count = 10
    cities = generate_cities(count)
    assert len(cities) == count
    # Check that it's a list of tuples (x, y)
    assert isinstance(cities[0], tuple)
    assert len(cities[0]) == 2

def test_calculate_distance():
    """Verify the distance math (Pythagorean theorem)."""
    city1 = (0, 0)
    city2 = (3, 4) # A 3-4-5 triangle
    dist = calculate_distance(city1, city2)
    assert dist == 5.0

def test_solve_tsp():
    """Verify the greedy solver visits all cities."""
    cities = [(0,0), (1,1), (2,2)]
    route, distance = solve_tsp(cities)
    # The route should contain all original cities
    assert len(route) == 3
    # Distance should be greater than zero
    assert distance > 0