import sys
from datetime import datetime
from task5_contact_book import (
    load_contacts, save_contacts, add_contact,
    search_contacts, delete_contact,
)


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)

    def flush(self):
        for s in self.streams:
            s.flush()

    def print_contacts(contacts):
        if not contacts:
            print("  (no contacts)")
            return
        for i, c in enumerate(contacts, 1):
            print(f"  {i}. {c['name']} | {c['phone']} | {c['email']}")

def main():
    log_file = open("sample_output.txt", "a")
    original_stdout = sys.stdout
    sys.stdout = Tee(sys.stdout, log_file)

    try:
        print(f"\n=== Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
        print("=" * 40)
        print("Contact Book")
        print("=" * 40)

        contacts = load_contacts()

        while True:
            print("\nOptions:")
            print("  1. Add contact")
            print("  2. View all contacts")
            print("  3. Search by name")
            print("  4. Delete a contact")
            print("  5. Exit")

            choice = input("Choose an option (1-5): ").strip()

            if choice == "1":
                try:
                    name = input("Name: ")
                    phone = input("Phone: ")
                    email = input("Email: ")
                    add_contact(contacts, name, phone, email)
                    save_contacts(contacts)
                    print(f"Contact '{name.strip()}' added.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == "2":
                print("\nAll contacts:")
                print_contacts(contacts)

            elif choice == "3":
                query = input("Search name: ").strip()
                matches = search_contacts(contacts, query)
                print(f"\n{len(matches)} match(es) for '{query}':")
                print_contacts(matches)
            elif choice == "4":
                if not contacts:
                    print("No contacts to delete.")
                    continue
                print("\nCurrent contacts:")
                print_contacts(contacts)

                try:
                    idx = int(input("Number to delete: "))
                    removed = delete_contact(contacts, idx - 1)
                    save_contacts(contacts)
                    print(f"Deleted: {removed['name']}")
                except ValueError:
                    print("Please enter a number.")
                except IndexError as e:
                    print(f"Error: {e}")

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Please enter 1-5.")

    except KeyboardInterrupt:
        print("\n\nInterrupted. Goodbye!")

    finally:
        sys.stdout = original_stdout
        log_file.close()


if __name__ == "__main__":
    main()
