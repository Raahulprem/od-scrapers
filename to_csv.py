import csv
import json

# Load JSON data from a file
input_file = "scraped_apps.json"
output_file = "scraped_apps.csv"

with open(input_file, "r", encoding="utf-8") as file:
    json_data = json.load(file)  # Load JSON data from the file

# Function to flatten nested JSON
def flatten_json(data, parent_key="", sep="_"):
    items = []
    for key, value in data.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict):
            items.extend(flatten_json(value, new_key, sep=sep).items())
        elif isinstance(value, list):
            items.append((new_key, ", ".join(map(str, value))))
        else:
            items.append((new_key, value))
    return dict(items)

# Process and write the JSON array to a CSV file
with open(output_file, mode="w", newline="", encoding="utf-8") as file:
    # Flatten all JSON objects and collect fieldnames
    flattened_data = [flatten_json(item) for item in json_data]
    fieldnames = set(key for obj in flattened_data for key in obj.keys())
    
    writer = csv.DictWriter(file, fieldnames=sorted(fieldnames))
    writer.writeheader()
    writer.writerows(flattened_data)

print(f"Data successfully written to {output_file}")
