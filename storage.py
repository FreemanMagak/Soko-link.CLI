import json
import os

FILE = "data/db.json"


def load():
    if not os.path.exists(FILE):
        return {"farmers": [], "buyers": [], "listings": [], "orders": []}
    with open(FILE, "r") as f:
        return json.load(f)


def save(data):
    all_data = load()
    all_data.update(data)
    os.makedirs("data", exist_ok=True)
    with open(FILE, "w") as f:
        json.dump(all_data, f, indent=2)

