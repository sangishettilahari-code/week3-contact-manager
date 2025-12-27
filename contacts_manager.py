import json
import csv
import os
from datetime import datetime

# ---------- FILE NAMES ----------
DATA_FILE = "contacts.json"
BACKUP_FILE = "contacts_backup.json"

# ---------- GLOBAL DICTIONARY ----------
contacts = {}

# ---------- HELPER FUNCTIONS ----------
def clean_name(name):
    return name.strip().title()

def valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def valid_email(email):
    return "@" in email and "." in email

# ---------- FILE OPERATIONS ----------
def load_contacts():
    global contacts
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            contacts = json.load(f)
    else:
        contacts = {}

def save_contacts():
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def backup_contacts():
    with open(BACKUP_FILE, "w") as f:
        json.dump(contacts, f, indent=4)
    print(" Backup created successfully")

# ---------- ADD CONTACT ----------
def add_contact():
    name = clean_name(input("Enter Name: "))

    if name in contacts:
        print(" Contact already exists")
        return

    phone = input("Enter Phone (10 digits): ")
    if not valid_phone(phone):
        print(" Invalid phone number")
        return

    email = input("Enter Email: ")
    if not valid_email(email):
        print(" Invalid email")
        return

    group = input("Enter Group (Family/Friends/Work): ").title()

    contacts[name] = {
        "phone": phone,
        "email": email,
        "group": group,
        "created_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    save_contacts()
    print(" Contact added successfully")

# ---------- SEARCH CONTACT ----------
def search_contact():
    key = input("Enter name or phone to search: ").lower()
    found = False

    for name, data in contacts.items():
        if key in name.lower() or key in data["phone"]:
            display_contact(name, data)
            found = True

    if not found:
        print(" No contact found")

# ---------- UPDATE CONTACT ----------
def update_contact():
    name = clean_name(input("Enter name to update: "))

    if name not in contacts:
        print(" Contact not found")
        return

    phone = input("New phone (press Enter to skip): ")
    email = input("New email (press Enter to skip): ")
    group = input("New group (press Enter to skip): ")

    if phone:
        if valid_phone(phone):
            contacts[name]["phone"] = phone
        else:
            print(" Invalid phone")

    if email:
        if valid_email(email):
            contacts[name]["email"] = email
        else:
            print(" Invalid email")

    if group:
        contacts[name]["group"] = group.title()

    save_contacts()
    print(" Contact updated")

# ---------- DELETE CONTACT ----------
def delete_contact():
    name = clean_name(input("Enter name to delete: "))

    if name not in contacts:
        print(" Contact not found")
        return

    confirm = input("Confirm delete (y/n): ").lower()
    if confirm == "y":
        del contacts[name]
        save_contacts()
        print(" Contact deleted")
    else:
        print(" Delete cancelled")

# ---------- DISPLAY ----------
def display_contact(name, data):
    print("-" * 40)
    print("Name  :", name)
    print("Phone :", data["phone"])
    print("Email :", data["email"])
    print("Group :", data["group"])
    print("Added :", data["created_on"])
    print("-" * 40)

def display_all():
    if not contacts:
        print(" No contacts available")
        return

    for name, data in contacts.items():
        display_contact(name, data)

# ---------- EXPORT ----------
def export_csv():
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email", "Group"])
        for name, d in contacts.items():
            writer.writerow([name, d["phone"], d["email"], d["group"]])
    print(" Exported to contacts.csv")

# ---------- STATISTICS ----------
def statistics():
    print(" Total Contacts:", len(contacts))

# ---------- MENU ----------
def menu():
    while True:
        print("""
📞 CONTACT MANAGEMENT SYSTEM
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. Display All
6. Export CSV
7. Backup
8. Statistics
9. Exit
""")
        choice = input("Choose (1-9): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            display_all()
        elif choice == "6":
            export_csv()
        elif choice == "7":
            backup_contacts()
        elif choice == "8":
            statistics()
        elif choice == "9":
            print(" Exiting program")
            break
        else:
            print(" Invalid choice")

# ---------- MAIN ----------
if __name__ == "__main__":
    load_contacts()
    menu()



