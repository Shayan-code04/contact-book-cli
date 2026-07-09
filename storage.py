import json
from model import Contact


def load_contacts(filename="contacts.json"):
    try:
        with open(filename, "r") as file:
            data = json.load(file)

        return [Contact.from_dict(item) for item in data]

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []

    except OSError as e:
        print(f"File error: {e}")
        return []


def save_contacts(contacts, filename="contacts.json"):
    try:
        with open(filename, "w") as file:
            json.dump(
                [contact.to_dict() for contact in contacts],
                file,
                indent=4
            )

    except OSError as e:
        print(f"Unable to save contacts: {e}")