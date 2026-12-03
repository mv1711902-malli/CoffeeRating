
from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "coffee.db"


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and table
def create_database():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            votes INTEGER DEFAULT 0
        )
    """)

    coffee_items = [
        ("Espresso",),
        ("Cappuccino",),
        ("Latte",),
        ("Cold Coffee",),
        ("Mocha",),
        ("Americano",)
    ]

    conn.executemany(
        "INSERT OR IGNORE INTO coffee (name) VALUES (?)",
        coffee_items
    )

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Display all coffee items
@app.route("/coffees", methods=["GET"])
def get_coffees():
    conn = get_db_connection()

    coffees = conn.execute(
        "SELECT * FROM coffee ORDER BY id"
    ).fetchall()

    conn.close()

    return jsonify([dict(item) for item in coffees])


# Update vote count
@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = get_db_connection()

    cursor = conn.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee not found"}), 404

    coffee = conn.execute(
        "SELECT * FROM coffee WHERE id = ?",
        (coffee_id,)
    ).fetchone()

    conn.close()

    return jsonify({
        "message": "Vote submitted successfully!",
        "coffee": dict(coffee)
    })


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
