from flask import Flask, request, jsonify
from flask_cors import CORS
from astar import astar_search

app = Flask(__name__)
CORS(app)

# Home route
@app.route("/")
def home():
    return "A* Algorithm Backend is Running"

@app.route("/run", methods=["POST"])
def run_algorithm():

    data = request.json
    weights = data["weights"]

    result = astar_search(weights)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)