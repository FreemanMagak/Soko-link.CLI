# SokoLink CLI

A command-line app where farmers post produce listings and buyers show interest.

## Features
- Register farmers (with location) and buyers
- Add, view, update and delete listings
- Buyers can be interested in many listings; a listing can have many buyers
- Data is saved in `data/db.json`

## OOP concepts
- Inheritance: Farmer and Buyer extend User
- One-to-many: Farmer to Listings
- Many-to-many: Buyers and Listings
- Encapsulation: validated properties

## Run
1. Install Python 3
2. `git clone <your-repo-url>` and `cd sokolink-cli`
3. `python3 main.py`
4. For db.json to work run `npx json-server db.json --port 3000`