"""Minimal JSON-backed contact book."""

import json
from pathlib import Path


class ContactBook:
    def __init__(self, path: str = "contacts.json") -> None:
        self.path = Path(path)

    def load(self) -> dict[str, str]:
        if not self.path.exists():
            return {}
        data = json.loads(self.path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in data.items()
        ):
            raise ValueError("Invalid contact file format.")
        return data

    def add(self, name: str, phone: str) -> None:
        if not name.strip() or not phone.strip():
            raise ValueError("Name and phone are required.")
        contacts = self.load()
        contacts[name.strip()] = phone.strip()
        self.path.write_text(json.dumps(contacts, indent=2), encoding="utf-8")


if __name__ == "__main__":
    print(f"Loaded {len(ContactBook().load())} contacts.")
