import json
import os

def save_to_file(data, filename):
    try:
        directory = os.path.dirname(filename) or "data"
        os.makedirs(directory, exist_ok=True)

        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        print(f"Data successfully saved to {filename}")
    except Exception as e:
        print(f"Error saving data to {filename}: {e}")