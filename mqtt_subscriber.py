import json
import time
import sys
import paho.mqtt.client as mqtt

# MQTT Broker Configurations
BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "smart_devices/course_project/users"

def on_connect(client, userdata, flags, rc, properties=None):
    """
    Callback for connection. Subscribes to the topic upon successful connection.
    """
    if rc == 0:
        print(f"Connected to MQTT broker: {BROKER}")
        print(f"Subscribing to topic: '{TOPIC}'...")
        client.subscribe(TOPIC, qos=1)
        print("Waiting for incoming messages. Press Ctrl+C to exit.")
    else:
        print(f"Connection failed with code {rc}")

def on_message(client, userdata, msg):
    """
    Callback when a message is received from the broker.
    Parses and formats the JSON payload.
    """
    print("\n" + "=" * 50)
    print(f"Received message on topic: {msg.topic}")
    print("=" * 50)
    
    try:
        # Decode binary payload
        payload_str = msg.payload.decode('utf-8')
        # Parse JSON to verify structure
        data = json.loads(payload_str)
        
        print(f"Successfully parsed JSON. Count of user profiles: {len(data)}")
        
        # Display a summary list of the received users
        print("\n--- RECEIVED DATA SUMMARY ---")
        for index, user in enumerate(data, start=1):
            print(f"[{index}] ID: {user.get('id')} | Name: {user.get('name')} | Email: {user.get('email')} | Company: {user.get('company', {}).get('name')}")
            
        print("=" * 50 + "\n")
        
    except json.JSONDecodeError as je:
        print(f"Error: Received message payload is not valid JSON. Detail: {je}")
    except Exception as e:
        print(f"Error parsing incoming message payload: {e}")

def run_subscriber():
    # Initialize MQTT client with callback API version 2 for paho-mqtt 2.x
    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Connecting subscriber client to {BROKER}:{PORT}...")
    try:
        client.connect(BROKER, PORT, keepalive=60)
        
        # Start blocking loop (this maintains connection and processes traffic)
        client.loop_forever()
        
    except KeyboardInterrupt:
        print("\nDisconnecting subscriber client cleanly...")
        client.disconnect()
        print("Subscriber stopped.")
    except Exception as e:
        print(f"Subscriber encountered error: {e}", file=sys.stderr)

if __name__ == "__main__":
    print("--- Starting Python MQTT Subscriber ---")
    run_subscriber()
