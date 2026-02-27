import json
import os


def settings_exist(filepath="settings.json"):
    # Check if these settings exist
    if os.path.exists(filepath):
        return True
    return False


class SettingsManager:

    def __init__(self, filepath="settings.json", default_settings=None):
        self.filepath = filepath
        self.settings = default_settings or {}

        # Load existing settings if the file exists
        if os.path.exists(self.filepath):
            self.load()
        else:
            self.save()  # Create file with defaults

    def load(self):
        """Load settings from the JSON file."""
        with open(self.filepath, "r") as f:
            self.settings = json.load(f)

    def save(self):
        """Save current settings to the JSON file."""
        with open(self.filepath, "w") as f:
            json.dump(self.settings, f, indent=4)

    def get(self, key, default=None):
        """Retrieve a setting with an optional default."""
        return self.settings.get(key, default)

    def set(self, key, value):
        """Update a setting and save immediately."""
        self.settings[key] = value
        self.save()

    def update(self, **kwargs):
        """Update multiple settings at once."""
        self.settings.update(kwargs)
        self.save()
