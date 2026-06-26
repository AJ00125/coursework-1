import json
import requests
import sys

# URL of the public REST API to retrieve user profiles.
# This API is selected because it is highly stable, has rich structured data,
# and complies with the rule to not use a weather API.
API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_user_data():
    """
    Fetches user/profile data from the selected REST API.
    Returns:
        list: A list of user dictionaries.
    """
    print(f"Connecting to API: {API_URL}...")
    try:
        response = requests.get(API_URL, timeout=10)
        
        # Check if the HTTP request was successful (status code 200)
        response.raise_for_status()
        
        data = response.json()
        print(f"Successfully retrieved {len(data)} user profiles.")
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}", file=sys.stderr)
        return None

def save_to_json(data, filename="output.json"):
    """
    Saves the retrieved Python dictionary/list structure into a formatted JSON file.
    Args:
        data (list/dict): The data to save.
        filename (str): The destination JSON filepath.
    """
    if data is None:
        print("No data to save.", file=sys.stderr)
        return False
        
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            # Save JSON with indentation for readability
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Data successfully saved to {filename}")
        return True
    except IOError as e:
        print(f"File writing error: {e}", file=sys.stderr)
        return False

if __name__ == "__main__":
    print("--- Starting Python API Integration Task ---")
    users = fetch_user_data()
    if users:
        save_to_json(users, "output.json")
        print("API Integration finished successfully.")
    else:
        print("API Integration failed.")
        sys.exit(1)
