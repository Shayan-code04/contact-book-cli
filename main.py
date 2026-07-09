
from model import Contact
from storage import load_contacts, save_contacts


contacts = load_contacts()


def display_menu():
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Save Contacts")
    print("6. Exit")


def add_contact():
    try:
        name = input("Enter Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        phone = input("Enter Phone: ").strip()

        if not phone.isdigit():
            print("Phone number must contain only digits.")
            return

        email = input("Enter Email: ").strip()

        if "@" not in email:
            print("Invalid email.")
            return

        contacts.append(Contact(name, phone, email))
        print("Contact added successfully.")

    except Exception as e:
        print(f"Error: {e}")


def view_contacts():
    if not contacts:
        print("No contacts available.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print(contact)


def search_contact():
    try:
        name = input("Enter name to search: ").strip().lower()

        found = False

        for contact in contacts:
            if contact.name.lower() == name:
                print("\nContact Found")
                print(contact)
                found = True

        if not found:
            print("No contact found.")

    except Exception as e:
        print(f"Error: {e}")


def delete_contact():
    try:
        name = input("Enter name to delete: ").strip().lower()

        before = len(contacts)

        contacts[:] = [
            contact
            for contact in contacts
            if contact.name.lower() != name
        ]

        if len(contacts) < before:
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    except Exception as e:
        print(f"Error: {e}")


def main():
    while True:
        display_menu()

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            add_contact()

        elif choice == 2:
            view_contacts()

        elif choice == 3:
            search_contact()

        elif choice == 4:
            delete_contact()

        elif choice == 5:
            save_contacts(contacts)
            print("Contacts saved successfully.")

        elif choice == 6:
            save_contacts(contacts)
            print("Contacts saved. Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()