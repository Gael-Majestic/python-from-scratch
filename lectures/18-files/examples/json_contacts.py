# Lecture 18 - a contact book that remembers its data between runs, in a JSON file.
# Run:  python lectures/18-files/examples/json_contacts.py

import json
import tempfile
from pathlib import Path


def load_contacts(path):
    """Return the saved contacts, or an empty list on the very first run."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_contacts(path, contacts):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2, ensure_ascii=False)


with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "contacts.json"

    print("Run 1:")
    contacts = load_contacts(path)  # no file yet
    print(f"  loaded {contacts} (first run, the file does not exist yet)")
    contacts.append({"name": "Thandi", "phone": "082 555 0101", "tags": ["family"]})
    contacts.append({"name": "Ben", "phone": "071 555 0199", "tags": [], "birthday": None})
    save_contacts(path, contacts)
    print(f"  saved {len(contacts)} contacts")

    print("\nThe file on disk (JSON text):")
    print(path.read_text(encoding="utf-8"))

    print("Run 2 (the program started again):")
    contacts = load_contacts(path)
    print(f"  loaded {len(contacts)} contacts: {[c['name'] for c in contacts]}")
    contacts[1]["tags"].append("work")
    save_contacts(path, contacts)

    print("\nRun 3:")
    contacts = load_contacts(path)
    print(f"  Ben's tags are now {contacts[1]['tags']}; his birthday is {contacts[1]['birthday']!r}")

    print("\nJSON to and from strings:")
    text = json.dumps({"ok": True, "count": 3, "missing": None})
    print(f"  json.dumps(...) = {text}   (true and null in JSON)")
    print(f"  json.loads(...) = {json.loads(text)}")

    assert contacts[1]["tags"] == ["work"] and contacts[1]["birthday"] is None
    assert json.loads(text) == {"ok": True, "count": 3, "missing": None}
