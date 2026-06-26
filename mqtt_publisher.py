import json
import os
import time
import paho.mqtt.client as mqtt
from api_client import fetch_user_data, save_to_json

# MQTT Broker Configurations
# Using HiveMQ's public broker sandbox for demonstration
BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "smart_devices/course_project/users"
DATA_FILE = "output.json"

def on_connect(client, userdata, flags, rc, properties=None):
    """
    Callback function triggered when the client connects to the broker.
    Note: Compatible with paho-mqtt v2.x callback signature.
    """
    if rc == 0:
        print(f"Successfully connected to MQTT Broker: {BROKER}")
    else:
        print(f"Failed to connect. Return code: {rc}")

def on_publish(client, userdata, mid, reason_code=None, properties=None):
    """
    Callback function triggered when a message is published.
    """
    print(f"Data message successfully published (mid: {mid})")

def publish_data():
    # Retrieve the API JSON data
    if not os.path.exists(DATA_FILE):
        print(f"{DATA_FILE} not found. Fetching fresh data...")
        users = fetch_user_data()
        if users:
            save_to_json(users, DATA_FILE)
        else:
            print("Error: Could not retrieve data to publish.")
            return

    # Load data from the output.json file
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Initialize MQTT client with callback API version 2 for paho-mqtt 2.x
    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_publish = on_publish

    print(f"Connecting to broker {BROKER}:{PORT}...")
    try:
        client.connect(BROKER, PORT, keepalive=60)
        
        # Start background loop
        client.loop_start()
        time.sleep(1)  # Allow connection to settle

        # Convert user data list to a single JSON string
        payload = json.dumps(data, indent=2)
        
        print(f"Publishing data payload to topic '{TOPIC}'...")
        result = client.publish(TOPIC, payload, qos=1)
        
        # Wait for the publish call to complete (block briefly)
        result.wait_for_publish()
        
        # Allow time for publisher callback to log
        time.sleep(2)
        
        # Stop loop and disconnect cleanly
        client.loop_stop()
        client.disconnect()
        print("Disconnected from MQTT Broker.")
        
    except Exception as e:
        print(f"An error occurred during MQTT operations: {e}")

if __name__ == "__main__":
    print("--- Starting Python MQTT Publisher ---")
    publish_data()
    print("Publisher execution completed.")
