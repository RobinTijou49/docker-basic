from flask import Flask, jsonify
from pathlib import Path
import random

app = Flask(__name__)

def load_quotes():
    with Path("data/quotes.txt").open() as fh:
        return [line.strip() for line in fh]

QUOTES = load_quotes()

@app.get("/quote")
def quote():
    return jsonify({"quote": random.choice(QUOTES)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
