import json
import os

def load_config(config_path="config.json"):
    """Loads project configuration from a JSON file."""
    if not os.path.exists(config_path):
        print(f"Warning: Configuration file not found at {config_path}. Using defaults.")
        return {}
    
    try:
        with open(config_path, "r") as file:
            config = json.load(file)
            return config
    except Exception as e:
        print(f"Error loading configuration: {e}")
        return {}

def log_message(message, level="INFO"):
    """Simple custom logging helper."""
    print(f"[{level}] {message}")