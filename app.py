
from flask import Flask, request, jsonify, render_template, Response

import sqlite3
import csv
import io
from datetime import datetime
from collections import deque

app = Flask(__name__)

DB = "parking.db"
command_queue = deque()


# Dashboard homepage

@app.route("/")
def dashboard():
    return render_template("index.html")


# Initialize database

def initialize_database():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sensor_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                distance REAL,
                status TEXT,
                device TEXT
            )
        """)


# Save incoming sensor readings

def save_reading(raw_data):
    try:
        distance, status = raw_data.strip().split(",", 1)
        distance = float(distance)
        status = status.strip().upper()

        if status not in ("AVAILABLE", "OCCUPIED"):
            return False

        with sqlite3.connect(DB) as conn:
            conn.execute("""
                INSERT INTO sensor_data
                (timestamp, distance, status, device)
                VALUES (?, ?, ?, ?)
            """, (
                datetime.now().isoformat(timespec="seconds"),
                distance,
                status,
                "Tinkercad-Arduino"
            ))

        print("Received:", distance, status)
        return True

    except (ValueError, sqlite3.Error) as error:
        print("Data processing error:", error)
        return False


# Tinkercad Serial Bridge endpoints

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/send", methods=["GET"])
def receive_serial():
    raw_data = request.args.get("out", "")

    if save_reading(raw_data):
        return "OK"

    return "Ignored", 400


@app.route("/cmd", methods=["GET", "POST"])
def commands():
    if request.method == "POST":
        data = request.get_json(silent=True)

        if isinstance(data, dict):
            command = data.get("cmd", "")
        else:
            command = request.get_data(as_text=True)

        if command:
            command_queue.append(command)

        return jsonify({"status": "queued"})

    if command_queue:
        return command_queue.popleft()

    return ""


# View stored sensor readings

@app.route("/records", methods=["GET"])
def get_records():
    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM sensor_data ORDER BY id DESC"
        ).fetchall()

    return jsonify({"records": [dict(row) for row in rows]})


# Export all sensor readings to CSV

@app.route("/export-csv", methods=["GET"])
def export_csv():
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Timestamp",
        "Distance (cm)",
        "Status",
        "Device"
    ])

    with sqlite3.connect(DB) as conn:
        rows = conn.execute("""
            SELECT id, timestamp, distance, status, device
            FROM sensor_data
            ORDER BY id DESC
        """).fetchall()

    writer.writerows(rows)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=parking_sensor_data.csv"
        }
    )


# Run Flask server

if __name__ == "__main__":
    initialize_database()
    app.run(host="127.0.0.1", port=8081, debug=False)
