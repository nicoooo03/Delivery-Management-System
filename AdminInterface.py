import os
import ast
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_file_path(filename):
    return os.path.join(BASE_DIR, filename)

def admin_menu():
    while True:
        print("\n=== ADMIN PORTAL ===")
        print("1. User Management")
        print("2. Driver Management")
        print("3. Vehicle Management")
        print("4. Order Management")
        print("5. Feedbacks")
        print("6. Exit")

        choice = input("\nPlease enter your choice: ")
        match choice:
            case "1":
                user_management()
            case "2":
                driver_management()
            case "3":
                vehicle_manage()
            case "4":
                order_tracking_management()
            case "5":
                view_feedbacks()
            case "6":
                print("Exiting the system. Goodbye!")
                break
            case _:
                print("Invalid choice. Please select a valid option.")

def vehicle_manage():
    while True:
        print("\n=== VEHICLE MANAGEMENT ===")
        print("1. View Vehicles")
        print("2. Add Vehicle")
        print("3. Delete Vehicle")
        print("4. Search Vehicles")
        print("5. Back to Admin Menu")

        choice = input("\nPlease enter your choice: ")
        match choice:
            case "1":
                view_vehicle_list()
            case "2":
                add_new_vehicle()
            case "3":
                delete_vehicle_data()
            case "4":
                search_vehicles()
            case "5":
                break
            case _:
                print("Invalid choice.")

def view_vehicle_list():
    try:
        file_path = get_file_path("vehicles.txt")
        with open(file_path, "r") as file:
            print("\n--- Vehicle List ---")
            lines = file.readlines()
            if lines:
                for line in lines:
                    parts = line.strip().split(',')
                    if len(parts) >= 6:
                        print(f"ID: {parts[0]}, Plate: {parts[1]}, Model: {parts[2]}, Type: {parts[3]}, Status: {parts[4]}, Date: {parts[5]}")
                    else:
                        print(line.strip())
            else:
                print("No vehicles found.")
    except FileNotFoundError:
        print("Vehicle list file does not exist.")

def add_new_vehicle():
    vehicle_id = input("Please enter vehicle ID (e.g., V001):")
    plate_number = input("Please enter plate number:")
    model = input("Please enter vehicle model:")
    vehicle_type = input("Please enter vehicle type (Pickup/Lorry/Cargo Van/Motorcycle):")
    status = input("Please enter status (Available/In Use/Maintenance):")
    try:
        registration_date = input("Please enter registration date (YYYY-MM-DD):")

        file_path = get_file_path("vehicles.txt")
        with open(file_path, "a") as file:
            file.write(f"{vehicle_id},{plate_number},{model},{vehicle_type},{status},{registration_date}\n")
        print(f"Vehicle {vehicle_id} added successfully.")
    except ValueError:
        print("Invalid date format.")

def delete_vehicle_data():
    vehicle_id = input("Enter vehicle ID to delete: ")
    file_path = get_file_path("vehicles.txt")
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        updated_lines = [line for line in lines if not line.strip().startswith(f"{vehicle_id},")]
        
        if len(updated_lines) != len(lines):
            with open(file_path, "w") as file:
                file.writelines(updated_lines)
            print(f"Vehicle {vehicle_id} has been deleted.")
        else:
            print(f"Vehicle {vehicle_id} not found.")
    except FileNotFoundError:
        print("Vehicle list file does not exist.")

def search_vehicles():
    search_term = input("Enter vehicle ID or model to search: ").lower()
    file_path = get_file_path("vehicles.txt")
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
            found = False
            print("\n--- Search Results ---")
            for line in lines:
                if search_term in line.lower():
                    parts = line.strip().split(',')
                    if len(parts) >= 6:
                        print(f"ID: {parts[0]}, Plate: {parts[1]}, Model: {parts[2]}, Type: {parts[3]}, Status: {parts[4]}, Date: {parts[5]}")
                    else:
                        print(line.strip())
                    found = True
            if not found:
                print("No matching vehicles found.")
    except FileNotFoundError:
        print("Vehicle list file does not exist.")

def driver_management():
    while True:
        print("\n=== DRIVER MANAGEMENT ===")
        print("1. View All Drivers")
        print("2. Add Driver Profile")
        print("3. Update Driver Profile")
        print("4. Assign Order to Driver")
        print("5. Back to Admin Menu")
        
        choice = input("\nEnter your choice: ")
        match choice:
            case "1":
                driver_status()
            case "2":
                add_driver()
            case "3":
                update_driver_profile()
            case "4":
                assign_order_to_driver()
            case "5":
                break
            case _:
                print("Invalid Choice.")

def add_driver():
    import ast
    
    driver_name = input("\nEnter Driver Name (must match username in UserDetails): ")
    
    file_path = get_file_path('UserDetails.txt')
    valid_driver = False
    with open(file_path, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) >= 3 and parts[0] == driver_name and parts[2] == 'driver':
                valid_driver = True
                break
    
    if not valid_driver:
        print(f"Driver '{driver_name}' not found in UserDetails as a driver user.")
        print("Please ensure the driver is registered as a 'driver' user first.")
        return
    
    while True:
        contact = input("Enter Contact Info: ")
        if contact.isdigit() and len(contact) > 0:
            break
        else:
            print("Invalid contact. Please enter a valid contact number.\n")
    
    while True:
        address = input("Enter Address: ")
        if len(address) > 0:
            break
        else:
            print("Invalid address. Please enter a valid address.\n")

    license_num = input("Enter Driving License: ")

    while True:
        health_report = input("Enter Health Report (Healthy/Unwell): ")
        if health_report.lower() in ['healthy', 'unwell']:
            if health_report.lower() == 'unwell':
                medical_condition = input("Please state your medical condition: ")
                health_report = f"Unwell ({medical_condition})"
            break
        else:
            print("Invalid health report. Please enter 'Healthy' or 'Unwell'.\n")

    while True:
        availability = input("Enter Availability (Yes/No): ")
        if availability.lower() in ['yes', 'no']:
            availability = availability.capitalize() if availability else availability
            break
        else:
            print("Invalid availability. Please enter 'Yes' or 'No'.\n")
    
    profile_data = {
        'Name': driver_name,
        'Contact': contact,
        'Address': address,
        'License': license_num,
        'Health Report': health_report,
        'Availability': availability
    }
    
    save_driver_profile(driver_name, profile_data)
    print(f"Driver profile for {driver_name} added successfully!\n")

def save_driver_profile(driver_name, profile_data):
    file_path = get_file_path('DriverProfile.txt')
    drivers = {}
    
    try:
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    name, data_str = parts
                    drivers[name] = ast.literal_eval(data_str)
    except FileNotFoundError:
        pass
    
    drivers[driver_name] = profile_data
    
    with open(file_path, 'w') as file:
        for name, data in drivers.items():
            file.write(f"{name}: {data}\n")

def update_driver_profile():
    import ast
    
    file_path = get_file_path('DriverProfile.txt')
    drivers = {}
    
    try:
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    name, data_str = parts
                    drivers[name] = ast.literal_eval(data_str)
    except FileNotFoundError:
        print("No driver profiles found.")
        return
    
    if not drivers:
        print("No drivers available to update.")
        return
    
    print("\n--- Available Drivers ---")
    for i, driver_name in enumerate(drivers):
        print(f"{i + 1}. {driver_name}")
    
    driver_name = input("\nEnter Driver Name to update (or 0 to go back): ")
    
    if driver_name == '0':
        return
    
    if driver_name not in drivers:
        print("Driver not found.\n")
        return
    
    print("\nCurrent Profile:", drivers[driver_name])

    while True:
        new_contact = input("Enter new contact info (leave blank to keep current): ")
        if new_contact == "" or (new_contact.isdigit() and len(new_contact) > 0):
            break
        else:
            print("Invalid contact. Please enter a valid contact number.\n")

    while True:
        new_address = input("Enter new address (leave blank to keep current): ")
        if new_address == "" or len(new_address) > 0:
            break
        else:
            print("Invalid address. Please enter a valid address.\n")

    new_license = input("Enter new driving license (leave blank to keep current): ")

    while True:
        new_health_report = input("Enter Health Report (Healthy/Unwell) (leave blank to keep current): ")
        if new_health_report == "" or new_health_report.lower() in ['healthy', 'unwell']:
            if new_health_report.lower() == 'unwell':
                medical_condition = input("Please state your medical condition: ")
                new_health_report = f"Unwell ({medical_condition})"
            break
        else:
            print("Invalid health report. Please enter 'Healthy' or 'Unwell'.\n")

    while True:
        new_availability = input("Enter Availability (Yes/No) (leave blank to keep current): ")
        if new_availability == "" or (new_availability.lower() in ['yes', 'no']):
            new_availability = new_availability.capitalize() if new_availability else new_availability
            break
        else:
            print("Invalid availability. Please enter 'Yes' or 'No'.\n")

    drivers[driver_name] = {
        'Name': drivers[driver_name]['Name'],
        'Contact': new_contact or drivers[driver_name]['Contact'],
        'Address': new_address or drivers[driver_name]['Address'],
        'License': new_license or drivers[driver_name]['License'],
        'Health Report': new_health_report or drivers[driver_name]['Health Report'],
        'Availability': new_availability or drivers[driver_name]['Availability']
    }
    
    with open(file_path, 'w') as file:
        for name, data in drivers.items():
            file.write(f"{name}: {data}\n")
    
    print(f"Driver {driver_name} updated successfully!\n")

def driver_status():
    view_driver_status()

def view_driver_status():
    try:
        file_path = get_file_path("DriverProfile.txt")
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    driver_name = parts[0]
                    profile = ast.literal_eval(parts[1])
                    print(f"\nDriver: {driver_name}")
                    print(f"  Contact: {profile.get('Contact', 'N/A')}")
                    print(f"  Address: {profile.get('Address', 'N/A')}")
                    print(f"  License: {profile.get('License', 'N/A')}")
                    print(f"  Health Report: {profile.get('Health Report', 'N/A')}")
                    print(f"  Availability: {profile.get('Availability', 'N/A')}")
    except FileNotFoundError:
        print("No driver profiles found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def view_tasks():
    try:
        file_path = get_file_path("DriverProfile.txt")
        with open(file_path, 'r') as file:
            print("\n--- All Driver Tasks ---")
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    driver_name = parts[0]
                    profile = ast.literal_eval(parts[1])
                    print(f"\nDriver: {driver_name}")
                    if 'Shipment' in profile and profile['Shipment']:
                        for i, shipment in enumerate(profile['Shipment'], 1):
                            print(f"  Order {i}: {shipment.get('Order ID', 'N/A')} - Assigned On {shipment.get('Assigned On', 'N/A')}")
                    else:
                        print("  No orders assigned.")
    except FileNotFoundError:
        print("No driver profiles found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def assign_order_to_driver():
    file_path = get_file_path('DriverProfile.txt')
    drivers = {}
    
    try:
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    name, data_str = parts
                    drivers[name] = ast.literal_eval(data_str)
    except FileNotFoundError:
        print("No driver profiles found.")
        return
    
    if not drivers:
        print("No drivers available.")
        return
    
    print("\n--- Available Drivers ---")
    driver_list = list(drivers.keys())
    for i, driver_name in enumerate(driver_list, 1):
        print(f"{i}. {driver_name}")
    
    try:
        driver_index = int(input("\nSelect driver number: "))
        if 1 <= driver_index <= len(driver_list):
            selected_driver = driver_list[driver_index - 1]
        else:
            print("Invalid driver selection.")
            return
    except ValueError:
        print("Invalid input.")
        return
    
    folder_path = get_file_path('Orders')
    if not os.path.exists(folder_path):
        print("No orders folder found.")
        return
    
    try:
        orders = [file for file in os.listdir(folder_path) if file.endswith(".txt") and file != "all order list.txt"]
        if not orders:
            print("No orders found.")
            return
        
        print("\n--- Available Orders ---")
        for i, order in enumerate(orders, 1):
            print(f"{i}. {order}")
        
        try:
            order_index = int(input("\nSelect order number to assign: "))
            if 1 <= order_index <= len(orders):
                selected_order = orders[order_index - 1]
                
                if 'Shipment' not in drivers[selected_driver]:
                    drivers[selected_driver]['Shipment'] = []
                
                drivers[selected_driver]['Shipment'].append({
                    'Order ID': selected_order,
                    'Assigned On': datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                })
                
                with open(file_path, 'w') as file:
                    for name, data in drivers.items():
                        file.write(f"{name}: {data}\n")
                
                print(f"Order assigned to {selected_driver} successfully.")
            else:
                print("Invalid order selection.")
        except ValueError:
            print("Invalid input.")
    except Exception as e:
        print(f"An error occurred: {e}")

def get_driver_profile(driver_name):
    file_path = get_file_path('DriverProfile.txt')
    try:
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    name, data_str = parts
                    if name == driver_name:
                        return ast.literal_eval(data_str)
    except FileNotFoundError:
        pass
    return None

def view_feedbacks():
    feedback_file = get_file_path('feedback/feedback.txt')
    try:
        if os.path.exists(feedback_file):
            with open(feedback_file, 'r') as f:
                content = f.read()
                if content.strip():
                    print("\n--- All Feedbacks ---")
                    print(content)
                else:
                    print("No feedbacks found.")
        else:
            print("No feedbacks found.")
    except Exception as e:
        print(f"An error occurred: {e}")


def user_management():
    while True:
        print("\n=== USER MANAGEMENT ===")
        print("1. View All Users")
        print("2. Add New User")
        print("3. Delete User")
        print("4. Back to Admin Menu")
        
        choice = input("\nPlease enter your choice: ")
        match choice:
            case "1":
                view_all_users()
            case "2":
                add_user()
            case "3":
                delete_user()
            case "4":
                break
            case _:
                print("Invalid choice.")

def view_all_users():
    file_path = get_file_path("UserDetails.txt")
    try:
        with open(file_path, "r") as file:
            print("\n--- All Users ---")
            for line in file:
                parts = line.strip().split(',')
                if len(parts) >= 3:
                    print(f"Username: {parts[0]}, Type: {parts[2]}")
    except FileNotFoundError:
        print("User details file does not exist.")

def add_user():
    import hashlib
    username = input("Enter username: ")
    while True:
        password = input("Enter password (at least 6 characters): ")
        if len(password) < 6:
            print("Password must be at least 6 characters.")
        else:
            break
    while True:
        user_type = input("Enter user type (user/driver): ").lower()
        if user_type in ['user', 'driver']:
            break
        print("Invalid user type.")
    
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    file_path = get_file_path("UserDetails.txt")
    
    with open(file_path, "r") as file:
        for line in file:
            parts = line.strip().split(',')
            if len(parts) >= 1 and parts[0] == username:
                print("Username already exists.")
                return
    
    with open(file_path, "a") as file:
        file.write(f"{username},{hashed_password},{user_type}\n")
    print("User added successfully.")

def delete_user():
    username = input("Enter username to delete: ")
    file_path = get_file_path("UserDetails.txt")
    
    if username == "Admin01":
        print("Cannot delete admin account.")
        return
    
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
        
        updated_lines = [line for line in lines if not line.startswith(f"{username},")]
        
        if len(updated_lines) != len(lines):
            with open(file_path, "w") as file:
                file.writelines(updated_lines)
            print(f"User {username} deleted successfully.")
        else:
            print(f"User {username} not found.")
    except FileNotFoundError:
        print("User details file does not exist.")

def order_tracking_management():
    while True:
        print("\n=== ORDER MANAGEMENT ===")
        print("1. View All Orders")
        print("2. Update Order Status")
        print("3. Back to Admin Menu")
        
        choice = input("\nPlease enter your choice: ")
        match choice:
            case "1":
                view_all_orders()
            case "2":
                update_order_status()
            case "3":
                break
            case _:
                print("Invalid choice.")

def view_all_orders():
    orders_path = get_file_path('Orders/all order list.txt')
    try:
        with open(orders_path, 'r') as f:
            print("\n--- All Orders ---")
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print("No orders found.")

def update_order_status():
    tracking_file = get_file_path('order_tracking.txt')
    
    if not os.path.exists(tracking_file):
        print("No orders found.")
        return
    
    print("\n--- Available Orders ---")
    orders = []
    try:
        with open(tracking_file, 'r') as f:
            for line in f:
                if line.strip():
                    print(line.strip())
                    orders.append(line.strip())
    except Exception as e:
        print(f"Error reading orders: {e}")
        return
    
    if not orders:
        print("No orders found.")
        return
    
    order_input = input("\nEnter the order (e.g., username-ordernumber): ")
    
    parts = order_input.strip().split('-')
    if len(parts) < 2:
        print("Invalid format. Use format: username-ordernumber")
        return
    
    username = '-'.join(parts[:-1])
    try:
        order_num = int(parts[-1])
    except ValueError:
        print("Invalid order number.")
        return
    
    print("Select new status:")
    print("1. Order Placed (10%)")
    print("2. Processing (25%)")
    print("3. Shipped (50%)")
    print("4. Out for Delivery (75%)")
    print("5. Delivered (100%)")
    
    status_choice = input("Enter choice: ")
    status_map = {
        '1': ('Order Placed', 10),
        '2': ('Processing', 25),
        '3': ('Shipped', 50),
        '4': ('Out for Delivery', 75),
        '5': ('Delivered', 100)
    }
    
    if status_choice in status_map:
        status, progress = status_map[status_choice]
        
        lines = []
        if os.path.exists(tracking_file):
            with open(tracking_file, 'r') as f:
                lines = f.readlines()
        
        new_lines = []
        updated = False
        for line in lines:
            if f"{username}-{order_num}" in line:
                new_lines.append(f"{username}-{order_num},Status:{status},Progress:{progress}\n")
                updated = True
            else:
                new_lines.append(line)
        
        if not updated:
            new_lines.append(f"{username}-{order_num},Status:{status},Progress:{progress}\n")
        
        with open(tracking_file, 'w') as f:
            f.writelines(new_lines)
        
        print(f"Order {order_num} status updated to {status}.")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    admin_menu()
