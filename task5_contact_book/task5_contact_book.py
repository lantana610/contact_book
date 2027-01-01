import json
import os


CONTACTS_FILE = "contacts.json"


def load_contacts(path=CONTACTS_FILE):
    """Load contacts from JSON file. Returns [] if file missing or empty."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []