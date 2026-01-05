import json
import re

DATA_FILE = "contacts_data.json"

# Load contacts from file (if file exists)
def load_contacts():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# Save contacts to file
def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# Phone number validation (basic)
def validate_phone(phone):
    phone = re.sub(r"\D", "", phone)
    if len(phone) == 10:
        return phone
    return None

# Add new contact
def add_contact(contacts):
    print("\nAdd New Contact")

    name = input("Name: ").strip()
    if not name:
        print("Name is required.")
        return

    if name in contacts:
        print("Contact already exists.")
        return

    phone = validate_phone(input("Phone: "))
    if not phone:
        print("Invalid phone number.")
        return

    email = input("Email (optional): ").strip()
    group = input("Group (Friends / Work / Family): ").strip()
    if not group:
        group = "Other"

    contacts[name] = {
        "phone": phone,
        "email": email,
        "group": group
    }

    save_contacts(contacts)
    print("Contact saved successfully.")

# Search contact by name (partial)
def search_contact(contacts):
    keyword = input("Search name: ").lower()
    found = False

    for name, details in contacts.items():
        if keyword in name.lower():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            print("Group:", details["group"])
            found = True

    if not found:
        print("No matching contact found.")

# Update existing contact
def update_contact(contacts):
    name = input("Enter name to update: ")
    if name not in contacts:
        print("Contact not found.")
        return

    new_phone = input("New phone (press Enter to skip): ")
    if new_phone:
        phone = validate_phone(new_phone)
        if phone:
            contacts[name]["phone"] = phone

    new_email = input("New email (press Enter to skip): ")
    if new_email:
        contacts[name]["email"] = new_email

    new_group = input("New group (press Enter to skip): ")
    if new_group:
        contacts[name]["group"] = new_group

    save_contacts(contacts)
    print("Contact updated.")

# Delete contact
def delete_contact(contacts):
    name = input("Enter name to delete: ")
    if name not in contacts:
        print("Contact not found.")
        return

    confirm = input("Are you sure? (y/n): ").lower()
    if confirm == "y":
        del contacts[name]
        save_contacts(contacts)
        print("Contact deleted.")

# Display all contacts
def view_all_contacts(contacts):
    if not contacts:
        print("No contacts available.")
        return

    for name, info in contacts.items():
        print("\nName:", name)
        print("Phone:", info["phone"])
        print("Email:", info["email"])
        print("Group:", info["group"])

# Menu
def show_menu():
    print("""
Contact Management System
-------------------------
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Exit
""")

def main():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input("Choose option (1-6): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            view_all_contacts(contacts)
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

main()
