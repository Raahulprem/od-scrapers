import requests
from requests.auth import HTTPBasicAuth
import json

url_base = "https://rare-tahr-54350.upstash.io"
auth_token = 'Bearer AdROAAIjcDE4ODM2YWY3ZDAzZWI0Y2Q3YjMzYjYzNDI0ZDBmMTYyNnAxMA'  # Ensure this is correct

print(f"Using auth token: {auth_token}")  # Debug print to check the token

headers = {
    'Authorization': auth_token
}

# Get all keys
keys_url = f"{url_base}/keys/*"
print(f"Requesting keys from: {keys_url}")
keys_resp = requests.get(keys_url, headers=headers)

# Check for errors
if 'error' in keys_resp.json():
    print("Error fetching keys:", keys_resp.json()['error'])
    exit()

keys = keys_resp.json().get('result', [])

data = {}
print("Data:")
for key in keys:
    print(key)
    val_resp = requests.get(f"{url_base}/get/{key}", headers=headers)
    print(val_resp.json())
    data[key] = val_resp.json().get('result')
    print("--------------------------------")

# Save to file
with open("redis_export3.json", "w") as f:
    json.dump(data, f, indent=2)
