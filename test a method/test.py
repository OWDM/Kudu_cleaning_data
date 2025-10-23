import json

# Input JSON file
input_file = "/home/Musaed/Documents/GitHub/Kudu_cleaning_data/apify_batches copy/batch_34.json"
# Output text file
output_file = "34.txt"

# Load JSON
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# Extract links and write to file
with open(output_file, "w", encoding="utf-8") as f:
    for i, item in enumerate(data["startUrls"], start=1):
        f.write(f"link {i}:\n{item['url']}\n\n")

print(f"✅ Links saved to {output_file}")
