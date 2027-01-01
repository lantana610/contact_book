# contact_book

# Task 5: Simple Contact Book

## Objective
A contact book where users can add, view, search, and delete
contacts. Contacts are saved to a JSON file so they persist
between runs.

## How to run
    python3 main.py

## Features
- Add contact (name, phone, email) with empty-field validation
- View all contacts with numbering
- Search contacts by name (case-insensitive)
- Delete a contact by number
- Contacts saved to contacts.json and loaded at startup
- Every session logged to sample_output.txt

## Sample output
    All contacts:
      1. Ada Lovelace | 08012345678 | ada@example.com
      2. Grace Hopper | 08087654321 | grace@example.com

    Search name: ada
    1 match(es) for 'ada':
    1. Ada Lovelace | 08012345678 | ada@example.com

      ## Test cases
- Add valid contact → saved
- Add with empty field → error message
- Search by partial name → matches
- Delete valid number → removed
- Delete out-of-range → error message
