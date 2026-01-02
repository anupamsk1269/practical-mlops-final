import click
from utils import generate_cities, solve_tsp

@click.command()
@click.option("--count", default=10, help="Number of cities to visit.")
def run_tsp(count):
    cities = generate_cities(count)
    route, distance = solve_tsp(cities)
    click.echo(f"Visited {len(route)} cities.")
    click.echo(f"Total Distance: {distance:.2f}")

if __name__ == "__main__":
    run_tsp()