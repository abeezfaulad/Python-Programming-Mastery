"""Search contact records by case-insensitive name or email.

Run this module directly to see a small example.
"""


def search_contacts(contacts, query):
    needle = query.casefold()
    return [
        contact
        for contact in contacts
        if needle in contact.get("name", "").casefold()
        or needle in contact.get("email", "").casefold()
    ]


if __name__ == "__main__":
    print(
        search_contacts([{"name": "Ada Lovelace", "email": "ada@example.org"}], "ada")
    )
