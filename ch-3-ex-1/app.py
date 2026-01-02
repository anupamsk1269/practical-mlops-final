from flask import Flask, jsonify, request
from utils import generate_cities, solve_tsp

app = Flask(__name__)

# AWS specifically looks for 'application'
application = app 

@app.route("/")
def health_check():
    # The Load Balancer needs a 200 OK from the root path
    return "OK", 200
def home():
    return "TSP Optimization API. Use /solve?count=10 to run."

@app.route("/solve")
def solve():
    # Get the 'count' from the URL parameters (e.g., /solve?count=20)
    count = request.args.get('count', default=10, type=int)
    
    # Run your Chapter 2 logic
    cities = generate_cities(count)
    route, distance = solve_tsp(cities)
    
    # Return as JSON
    return jsonify({
        "status": "success",
        "cities_visited": len(route),
        "total_distance": round(distance, 2),
        "route": route
    })

if __name__ == "__main__":
   app.run(host='0.0.0.0', port=8080)