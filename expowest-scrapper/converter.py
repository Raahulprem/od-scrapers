import json

# File paths
input_file = "links_data.json"  # Change this to your actual input file name
output_file = "output.json"

# Load the JSON data from the input file
with open(input_file, "r", encoding="utf-8") as file:
    data = json.load(file)

# Convert data to the desired format
converted_data = []
for hall_name, exhibitors in data.items():
    for exhibitor in exhibitors:
        name = exhibitor[0].split("\n")[0]  # Extract name (before \n)
        lines = exhibitor[0].split("\n")
        booth = lines[1] if len(lines) > 1 else ""
        link = exhibitor[1]  # Extract link
        hall = hall_name  # Assign hall name
        converted_data.append({
            "company": name,
            "link": link,
            "hall": hall,
            "booth":booth
        })

# Save the transformed data to a new file
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(converted_data, file, indent=4)

print(f"Data successfully saved to {output_file}")
