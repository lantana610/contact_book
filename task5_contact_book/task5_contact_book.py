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

def save_contacts(contacts, path=CONTACTS_FILE):
    """Write contacts list to JSON file."""
    with open(path, "w") as f:
        json.dump(contacts, f, indent=2)

def add_contact(contacts, name, phone, email):
    """Append a new contact. Raises ValueError if any field is empty."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    if not phone.strip():
        raise ValueError("Phone number cannot be empty.")
    if not email.strip():
        raise ValueError("Email cannot be empty.")

    
    contact = {
        "name": name.strip(),
        "phone": phone.strip(),
        "email": email.strip(),
    }
    contacts.append(contact)
    return contact

