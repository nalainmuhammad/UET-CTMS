import json
import os
from config import Config

def load_data(filename):
    """Load data from JSON file"""
    filepath = os.path.join(Config.DATA_DIR, Config.FILES[filename])
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_data(filename, data):
    """Save data to JSON file"""
    filepath = os.path.join(Config.DATA_DIR, Config.FILES[filename])
    
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

def get_next_id(data_list):
    """Get next available ID"""
    if not data_list:
        return 1
    ids = [item['id'] for item in data_list if 'id' in item]
    return max(ids) + 1 if ids else 1