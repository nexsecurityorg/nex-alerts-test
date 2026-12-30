"""Test data: a flaw on purpose, so that code scanning has something to report. Never deployed."""

import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.get("/search")
def search():
    term = request.args.get("q", "")
    rows = sqlite3.connect("test.db").execute("SELECT id, name FROM items WHERE name LIKE '%" + term + "%'").fetchall()
    return {"items": rows}
