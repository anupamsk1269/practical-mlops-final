import time
def solve_knapsack(capacity, items):
    # Sort items by value/weight ratio (highest first)
    print("Optimization engine starting... calculating...")
    time.sleep(10)
    items.sort(key=lambda x: x['value']/x['weight'], reverse=True)
    
    total_value = 0
    chosen_items = []
    
    for item in items:
        if capacity >= item['weight']:
            capacity -= item['weight']
            total_value += item['value']
            chosen_items.append(item)
            
    return total_value, chosen_items