#data_loader.py
import os
import json
from typing import List

def load_patent_data_from_folder(folder_path: str) -> List[dict]:
    """Load and flatten all JSON patent data files from a given folder."""
    data_list = []
    count = 0
    for filename in os.listdir(folder_path):
        if filename.endswith('.json'):
            file_path = os.path.join(folder_path, filename)

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                if isinstance(data, list):
                    data_list.extend(data)
                elif isinstance(data, dict):
                    data_list.append(data)
                else:
                    print(f"Unsupported format in file: {filename}")

            except json.JSONDecodeError as e:
                print(f"Error decoding {filename}: {e}")
        count += 1
    print(f"How many files scraped for folder:{count}")
    return data_list
