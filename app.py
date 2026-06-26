import json
import os
from flask import Flask, render_template, jsonify
from api_client import fetch_user_data, save_to_json

app = Flask(__name__)

# Filepath for output JSON data
DATA_FILE = "output.json"

def get_data():
    """
    Retrieves the data. If output.json exists, reads from it.
    Otherwise, fetches from the API, saves it to output.json, and returns it.
    """
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (IOError, json.JSONDecodeError):
            # If error reading file, fall back to fetching
            pass

    # Fetch data using the api_client module
    data = fetch_user_data()
    if data:
        save_to_json(data, DATA_FILE)
        return data
    return []

@app.route('/')
def index():
    """
    Renders the dashboard index.html with the user profiles list.
    """
    users = get_data()
    return render_template('index.html', users=users)

@app.route('/api/users')
def get_users_api():
    """
    Returns the JSON data directly via HTTP API.
    """
    users = get_data()
    return jsonify(users)

if __name__ == "__main__":
    # Start the Flask app locally on port 5001 to avoid conflicts
    print("Starting Flask web server on http://127.0.0.1:5001 ...")
    app.run(host="127.0.0.1", port=5001, debug=True)
