import json
import os

FILE = "data/db.json"


def load():
    if not os.path.exists(FILE):
        return {"farmers": [], "buyers": [], "listings": [], "orders": []}
    with open(FILE, "r") as f:
        return json.load(f)