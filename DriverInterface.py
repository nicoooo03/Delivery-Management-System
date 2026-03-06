import os
import ast
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_file_path(filename):
    return os.path.join(BASE_DIR, filename)

def get_driver_profile(driver_name):
    file_path = get_file_path('DriverProfile.txt')
    try:
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.strip().split(': ', 1)
                if len(parts) == 2:
                    profile_name, data_str = parts
                    if profile_name == driver_name:
                        return ast.literal_eval(data_str)
    except FileNotFoundError:
        pass
    return None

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

def view_my_profile(current_user):
    print(f"\n--- My Profile ---")
    profile = get_driver_profile(current_user)
    
    if profile:
        print(f"Name: {profile.get('Name', 'N/A')}")
        print(f"Contact: {profile.get('Contact', 'N/A')}")
        print(f"Address: {profile.get('Address', 'N/A')}")
        print(f"License: {profile.get('License', 'N/A')}")
        print(f"Health Report: {profile.get('Health Report', 'N/A')}")
        print(f"Availability: {profile.get('Availability', 'N/A')}")
    else:
        print("No profile found. Please contact admin to set up your profile.")

def view_routes():
    print("\n--- Available Routes ---")
    print("1. Johor - Kuala Lumpur - Butterworth - Kedah - Perlis")
    print("2. Johor - Kuala Lumpur - Terengganu - Kelantan")
    print("\n--- Round Trips Schedule ---")
    print("- Route 1: Two round trips daily")
    print("- Route 2: One round trip daily")

def calculate_turnaround():
    try:
        stopover_time = int(input("\nEnter Stopover Time at Each Hub (hours): "))
        route_choice = input("Enter Route (1 or 2): ")

        if route_choice == '1':
            stops = 4
        elif route_choice == '2':
            stops = 3
        else:
            print("Invalid Route. Try again.\n")
            return

        one_way_hours = stops * stopover_time
        total_hours = stops * stopover_time * 2
        delivery_time = datetime.now() + timedelta(hours=one_way_hours)
        print(f"\nTotal Turnaround Time for Route {route_choice}: {total_hours} hours")
        print(f"Estimated Delivery Time for Route {route_choice}: {delivery_time.strftime('%d/%m/%Y %H:%M:%S')}")
    except ValueError:
        print("Invalid input. Please enter a number.")

def view_assigned_orders(current_user):
    print(f"\n--- My Assigned Orders ---")
    profile = get_driver_profile(current_user)
    
    if profile and 'Shipment' in profile:
        shipments = profile['Shipment']
        if shipments:
            for i, shipment in enumerate(shipments, 1):
                order_id = shipment.get('Order ID', 'N/A')
                print(f"\n=== Order {i} ===")
                print(f"Order ID: {order_id}")
                print(f"Assigned On: {shipment.get('Assigned On', 'N/A')}")
                
                if order_id != 'N/A':
                    order_path = get_file_path(f'Orders/{order_id}')
                    try:
                        with open(order_path, 'r') as f:
                            order_details = f.read().strip()
                            print(f"\n{order_details}")
                    except FileNotFoundError:
                        print("Order file not found.")
                print("=" * 40)
        else:
            print("No assigned orders.")
    else:
        print("No assigned orders found.")

def update_my_status(current_user):
    profile = get_driver_profile(current_user)
    
    if not profile:
        print("No profile found. Please contact admin to set up your profile.")
        return
    
    print(f"\n--- Update My Status ---")
    print(f"Current Availability: {profile.get('Availability', 'N/A')}")
    
    while True:
        availability = input("Enter Availability (Yes/No): ")
        if availability.lower() in ['yes', 'no']:
            availability = availability.capitalize()
            break
        else:
            print("Invalid input. Please enter 'Yes' or 'No'.")
    
    profile['Availability'] = availability
    save_driver_profile(current_user, profile)
    print(f"Status updated successfully!")

def Driver_Menu(current_user=None):
    if current_user is None:
        print("Error: No user logged in.")
        return
    
    while True:
        print(f"\n=== DRIVER PORTAL ({current_user}) ===")
        print("1. View Assigned Orders")
        print("2. View My Profile")
        print("3. Update My Status")
        print("4. View Routes")
        print("5. Calculate Turnaround Time")
        print("6. Exit")
        
        choice = input("\nEnter your choice: ")

        match choice:
            case '1':
                view_assigned_orders(current_user)
            case '2':
                view_my_profile(current_user)
            case '3':
                update_my_status(current_user)
            case '4':
                view_routes()
            case '5':
                calculate_turnaround()
            case '6':
                print("Returning to main menu...")
                break
            case _:
                print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    Driver_Menu("Kenn")
