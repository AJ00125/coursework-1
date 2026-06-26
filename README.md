# Smart Devices Course Project: API & MQTT System Integration

**Course:** Programming of Smart Devices  
**Task:** Build a Python application that integrates public REST APIs, hosts a web browser visualization (Flask), and communicates data payload via MQTT messaging.

---

## 1. Project Overview & Architecture

This project implements an integrated sensor/device metadata directory. It retrieves rich mock node/profile data from a public API, structures it into local files, provides an elegant glassmorphism web dashboard, and integrates MQTT message passing to model telemetry communication.

### Design Principles:
1. **API Integration**: Connects to the public REST API `https://jsonplaceholder.typicode.com/users` (complying with the instruction **not** to use a weather API) to download data.
2. **Data Storage**: Caches data to a structured `output.json` file.
3. **Web Dashboard**: Built using Flask to serve a premium, responsive dark-themed dashboard mapping nodes/users in a cards layout.
4. **MQTT Communication**: Uses `paho-mqtt` (version 2.x callback API) to connect to `broker.hivemq.com` and coordinate publisher and subscriber message flows.

---

## 2. Project Directory Structure

```
smart devices/
├── api_client.py         # Pulls data from external REST API and writes output.json
├── app.py                # Flask application to serve the dashboard and API routes
├── templates/
│   └── index.html        # HTML5/CSS3 visualization UI with Outfit font and dynamic JS
├── mqtt_publisher.py     # Reads output.json and publishes payload to MQTT broker
├── mqtt_subscriber.py    # Listens on topic and parses received payload back to data
├── requirements.txt      # Project dependencies list
└── README.md             # This assignment documentation, summary & conclusions
```

---

## 3. Setup and Installation

### Prerequisites
- Python 3.12 or higher.
- A terminal shell with package installer `pip3`.

### 1. Install Dependencies
Run the command below in the project root directory:
```bash
pip3 install -r requirements.txt
```

---

## 4. Code Documentation & Samples

### Part A: Python API Integration (`api_client.py`)
This script uses the `requests` library to connect to the JSONPlaceholder API, handles exceptions, retrieves the JSON object array, and writes it to a file.

**Code Sample:**
```python
import json
import requests

API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_user_data():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status() # Raise exception for bad HTTP status
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error connecting: {e}")
        return None

def save_to_json(data, filename="output.json"):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
```

---

### Part B: Web Dashboard Application (`app.py`)
A Flask web application running on port `5001`. It reads the cached JSON data from `output.json` and serves it to the browser.

**Code Sample:**
```python
from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

@app.route('/')
def index():
    with open("output.json", "r") as f:
        users = json.load(f)
    return render_template("index.html", users=users)

@app.route('/api/users')
def get_users_api():
    with open("output.json", "r") as f:
        users = json.load(f)
    return jsonify(users)
```

---

### Part C: MQTT Integration (`mqtt_publisher.py` & `mqtt_subscriber.py`)
Using the paho-mqtt client library, the publisher reads `output.json` and sends the payload to `broker.hivemq.com` on the topic `smart_devices/course_project/users`. The subscriber runs concurrently, receives the payload, parses the JSON string back into a Python structure, and outputs a formatted list.

**Publisher Code Sample:**
```python
import paho.mqtt.client as mqtt

client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
client.connect("broker.hivemq.com", 1883, keepalive=60)
client.publish("smart_devices/course_project/users", json_string, qos=1)
```

**Subscriber Code Sample:**
```python
def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode('utf-8'))
    print(f"Successfully received {len(data)} user nodes.")
```

---

## 5. Execution Guide & Proof of Work

### Phase 1: API Integration & Data Fetching
Run `api_client.py` to fetch API data and write `output.json`:
```bash
python3 api_client.py
```
*Expected Output:*
```
--- Starting Python API Integration Task ---
Connecting to API: https://jsonplaceholder.typicode.com/users...
Successfully retrieved 10 user profiles.
Data successfully saved to output.json
API Integration finished successfully.
```

### Phase 2: Launch Flask Dashboard
Start the web dashboard server:
```bash
python3 app.py
```
Open a browser and navigate to:
- **Web UI Dashboard:** [http://127.0.0.1:5001/](http://127.0.0.1:5001/)
- **Raw JSON API:** [http://127.0.0.1:5001/api/users](http://127.0.0.1:5001/api/users)

### Phase 3: Run MQTT Telemetry
1. Open a new terminal tab and start the subscriber:
   ```bash
   python3 -u mqtt_subscriber.py
   ```
2. Open another terminal tab and run the publisher:
   ```bash
   python3 -u mqtt_publisher.py
   ```

*Subscriber proof of receipt:*
```
--- Starting Python MQTT Subscriber ---
Connecting subscriber client to broker.hivemq.com:1883...
Connected to MQTT broker: broker.hivemq.com
Subscribing to topic: 'smart_devices/course_project/users'...
Waiting for incoming messages.

==================================================
Received message on topic: smart_devices/course_project/users
==================================================
Successfully parsed JSON. Count of user profiles: 10
...
```

---

## 6. Short Summary & Conclusions

### Summary
In this project, we successfully integrated multiple fundamental layers of **Smart Device Architecture**:
1. **Ingestion Layer**: Fetched structured network profiles from a public REST API over HTTPS and converted the response payload to a stable local database file (`output.json`).
2. **Visual Presentation Layer**: Implemented a responsive Flask application using dynamic JavaScript and HTML5/CSS3. This renders device nodes, connection statuses, contact info, and geo-coordinates in a premium dashboard layout.
3. **Messaging & Transport Layer**: Established a publish-subscribe communication framework via MQTT. The publisher converts structured state data to a transmission-ready JSON string payload and publishes it over the internet using `broker.hivemq.com`. The subscriber listens for updates, parses incoming JSON string packets back to structured format, and outputs telemetry information.

### Conclusions
1. **MQTT vs. REST**: REST APIs are excellent for pulling static, request-response configurations or resource directories over HTTP. However, for low-latency, event-driven, or constrained smart environments, MQTT's lightweight publish-subscribe model on top of TCP is far superior and reduces transport overhead.
2. **Data Consistency**: Emitting JSON payloads over MQTT is highly effective for keeping remote subscriber nodes synchronized. Using structured schema serialization ensures interoperability across independent clients.
3. **Smart Gateways**: Python, Flask, and Paho-MQTT form an excellent suite of tools for building IoT edge gateways capable of processing, visualizing, and bridging cloud services and telemetry brokers.
