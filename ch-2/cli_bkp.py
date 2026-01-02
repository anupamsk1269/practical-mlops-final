import click
from utils import solve_knapsack

@click.command()
@click.option("--capacity", default=10, help="Capacity of the knapsack")
def optimize(capacity):
    # Hardcoded items for this exercise example
    items = [
        {"name": "Laptop", "value": 1000, "weight": 3},
        {"name": "Camera", "value": 500, "weight": 2},
        {"name": "Silver Bar", "value": 3000, "weight": 10}
    ]
    
    value, chosen = solve_knapsack(capacity, items)
    click.echo(f"Total Value: ${value}")
    click.echo(f"Items: {[i['name'] for i in chosen]}")

if __name__ == "__main__":
    optimize()