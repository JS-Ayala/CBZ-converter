import json
import os

def get_default_settings():
    return {
        "input_folder": "",
        "output_folder": "",
        "quality": 80,
        "max_width": 2048,
        "dark_mode": True,
        "extra_args": "",
    }

def load_settings(filename='settings.json'):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    else:
        settings = get_default_settings()
        save_settings(settings, filename)
        return settings

def save_settings(settings, filename='settings.json'):
    with open(filename, "w") as f:
        json.dump(settings, f, indent=4)