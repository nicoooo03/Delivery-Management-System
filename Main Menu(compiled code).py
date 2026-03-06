import UserInterface
import DriverInterface
import AdminInterface
import hashlib
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def log_activity(username, action):
    log_path = os.path.join(BASE_DIR, 'activity_log.txt')
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, 'a') as file:
        file.write(f"[{timestamp}] {username}: {action}\n")

def save_to_file(filename, data):
    file_path = os.path.join(BASE_DIR, filename)
    with open(file_path, 'a') as file:
        file.write(f"{data}\n")

def read_from_file(filename):
    file_path = os.path.join(BASE_DIR, filename)
    admin_account = "Admin01,Admin01Password,Admin"
    admin_hashed = f"Admin01,{hash_password('Admin01Password')},Admin"
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            admin_exists = any('Admin01,' in line for line in lines)
            if not admin_exists:
                save_to_file(filename, admin_hashed)
                lines.append(admin_hashed)
            return lines

    except FileNotFoundError:
        save_to_file(filename, admin_hashed)
        return [admin_hashed]


def register():
    print("\n--- Register New User ---")

    username = input("Enter username: ")
    
    while True:
        password = input("Enter password (at least 6 characters long): ")
        if len(password) < 6:
            print("Password must be at least 6 characters long. Please try again.")
        else:
            break

    while True:
        user_type = input("Are you a user or a driver? (User/Driver): ").lower()
        if user_type in ['user','driver']:
            break
        else:
            print("Invalid user type. Please try again.")

    user_records = read_from_file('UserDetails.txt')

    for record in user_records:
        parts = record.strip().split(',')
        if len(parts) >= 3:
            stored_username = parts[0]
            if username == stored_username:
                print("Username already exists. Please try again.")
                return

    hashed_password = hash_password(password)
    user_details = f"{username},{hashed_password},{user_type}"
    save_to_file('UserDetails.txt', user_details)
    log_activity(username, f"Registered as {user_type}")
    print("Registration successful!\n")

def login():
    print("\n--- Login ---")
    username = input("Enter username: ")
    password = input("Enter password: ")
    hashed_password = hash_password(password)

    user_records = read_from_file('UserDetails.txt')
    for record in user_records:
        parts = record.strip().split(',')
        if len(parts) == 3:
            stored_username, stored_password, stored_user_type = parts
            if username == stored_username and hashed_password == stored_password:
                print(f"Login successful! Welcome {stored_username}!")
                log_activity(username, "Logged in")
                return stored_user_type.lower(), stored_username

    print("Login failed. Please try again.")
    return None, None

def main_menu():
    while True:
        print("\n--- Main Menu ---")
        print("1. Register New User")
        print("2. Login")
        print("3. Exit")

        choice = input("Select an option (1-3): ")

        match choice:
            case '1':
                register()
            case '2':
                user_type, username = login()
                match user_type:
                    case 'user':
                        UserInterface.user(username)
                    case 'driver':
                        DriverInterface.Driver_Menu(username)
                    case 'admin':
                        AdminInterface.admin_menu()
                    case _:
                        pass
            case '3':
                print("Exiting the system... Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()




