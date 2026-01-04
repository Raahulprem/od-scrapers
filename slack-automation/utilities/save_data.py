import json


def save_data_to_json(data, filename="user_data.json"):
    
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
    print(f"Data successfully saved to {filename}")