import random
import requests
import time

API_URL = "http://127.0.0.1:5000/api/bin/readings"

bins = [{"id": 1, "capacity": 100}, {"id": 2, "capacity": 150}, {"id": 3, "capacity": 120}]

while True:
    for bin in bins:
        current_fill = random.randint(0, bin["capacity"])
        temperature = random.randint(20, 35)
        humidity = random.randint(30, 70)
        payload = {
            "bin_id": bin["id"],
            "current_fill": current_fill,
            "temperature": temperature,
            "humidity": humidity
        }
        try:
            requests.post(API_URL, json=payload)
            print(f"Sent data: {payload}")
        except:
            print("Backend not running!")
    time.sleep(5)
