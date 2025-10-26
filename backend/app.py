from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Bin metadata
bins = [
    {"id": 1, "location": "Street A", "capacity": 100},
    {"id": 2, "location": "Street B", "capacity": 150},
    {"id": 3, "location": "Street C", "capacity": 120}
]

# In-memory storage of readings
readings = []

# POST endpoint to receive sensor data
@app.route("/api/bin/readings", methods=["POST"])
def add_reading():
    data = request.json
    data["timestamp"] = datetime.now().isoformat()
    readings.append(data)
    # Check for full bin
    if data["current_fill"] >= next(bin["capacity"] for bin in bins if bin["id"] == data["bin_id"]):
        print(f"Alert: Bin {data['bin_id']} is full!")
    return jsonify({"message": "Reading added"}), 200

# GET all bins
@app.route("/api/bins", methods=["GET"])
def get_bins():
    return jsonify(bins), 200

# GET readings for a specific bin
@app.route("/api/bin/<int:bin_id>/readings", methods=["GET"])
def get_bin_readings(bin_id):
    bin_data = [r for r in readings if r["bin_id"] == bin_id]
    return jsonify(bin_data), 200

if __name__ == "__main__":
    app.run(debug=True)
