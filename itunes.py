import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

url = "https://itunes.apple.com/search"

# FIXED: Changed sys.argv to sys.argv[1]
query_parameters = {
    "entity": "song",
    "limit": 50,
    "term": sys.argv[1] 
}

try:
    response = requests.get(url, params=query_parameters)
    response.raise_for_status() 
    
    o = response.json()
    for result in o['results']:
        print(result['trackName'])

except requests.exceptions.RequestException as e:
    print(f"Network error occurred: {e}")
except json.JSONDecodeError:
    print("Error: Received an invalid response format from the server.")
