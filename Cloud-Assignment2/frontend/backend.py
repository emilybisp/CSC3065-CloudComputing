import json
from flask import Flask, jsonify
from flask import Response
from flask import request

import sqlite3

app = Flask(__name__)

DATABASE = "data_store.db"

# Function to connect to the database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Save input to the database
@app.route('/save_input', methods=['POST'])
def save_input():
    data = request.json
    text = data.get('text')
    label = data.get('label')

    if not text or not label:
        return jsonify({"error": True, "message": "Text and label are required."}), 400

    try:
        conn = get_db_connection()
        conn.execute("INSERT INTO inputs (text, label) VALUES (?, ?)", (text, label))
        conn.commit()
        conn.close()
        return jsonify({"error": False, "message": "Input saved successfully."})
    except sqlite3.IntegrityError:
        return jsonify({"error": True, "message": "Label must be unique."}), 400

# Retrieve input by label
@app.route('/retrieve_input', methods=['GET'])
def retrieve_input():
    label = request.args.get('label')
    if not label:
        return jsonify({"error": True, "message": "Label is required."}), 400

    conn = get_db_connection()
    row = conn.execute("SELECT text FROM inputs WHERE label = ?", (label,)).fetchone()
    conn.close()

    if row:
        return jsonify({"error": False, "text": row['text']})
    else:
        return jsonify({"error": True, "message": "No input found with that label."}), 404

@app.route('/')
def home():
    return "Flask is running!"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=80)