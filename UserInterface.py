import os
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_file_path(filename):
    return os.path.join(BASE_DIR, filename)

def get_tracking_info(current_user, order_number):
    tracking_file = get_file_path('order_tracking.txt')
    
    if os.path.exists(tracking_file):
        with open(tracking_file, 'r') as f:
            for line in f:
                if f"{current_user}-{order_number}" in line:
                    parts = line.strip().split(',')
                    if len(parts) >= 3:
                        status = parts[1].split(':')[1].strip() if len(parts) > 1 else 'Order Placed'
                        progress = int(parts[2].split(':')[1].strip()) if len(parts) > 2 else 10
                        
                        remaining = 100 - progress
                        eta_days = max(1, int(remaining / 10))
                        
                        status_map = {
                            10: 'Order Placed',
                            25: 'Processing',
                            50: 'Shipped',
                            75: 'Out for Delivery',
                            100: 'Delivered'
                        }
                        
                        return {
                            'status': status_map.get(progress, status),
                            'progress': str(progress),
                            'eta': f"{eta_days} day(s)"
                        }
    
    return {
        'status': 'Order Placed',
        'progress': '10',
        'eta': 'Calculating...'
    }

def update_order_tracking(current_user, order_number, status, progress):
    tracking_file = get_file_path('order_tracking.txt')
    
    lines = []
    updated = False
    if os.path.exists(tracking_file):
        with open(tracking_file, 'r') as f:
            lines = f.readlines()
    
    new_lines = []
    for line in lines:
        if f"{current_user}-{order_number}" in line:
            new_lines.append(f"{current_user}-{order_number},Status:{status},Progress:{progress}\n")
            updated = True
        else:
            new_lines.append(line)
    
    if not updated:
        new_lines.append(f"{current_user}-{order_number},Status:{status},Progress:{progress}\n")
    
    with open(tracking_file, 'w') as f:
        f.writelines(new_lines)

def username(current_user):
    return current_user


def user(current_user):
    while True:
        print(f"\n=== USER PORTAL ({current_user}) ===")
        print("1. Create New Order")
        print("2. Manage Orders")
        print("3. Feedback Centre")
        print("4. Help Centre")
        print("5. Exit")

        main_menu = input("\nEnter your choice: ").strip()

        while main_menu not in {"1", "2", "3", "4", "5"}:
            main_menu = input("Please enter a valid number (1-5): ").strip()

        match main_menu:
            case "1":
                new_order(current_user)
            case "2":
                view_order(current_user)
            case "3":
                feedback(current_user)
            case "4":
                help_center(current_user)
            case "5":
                print("Logging out...")
                return
            case _:
                print("Invalid choice. Please try again.")


def new_order(current_user):
    size = input("\nChoose The Size of Your Package: \n"
                 "1. Small (10-30cm)\n"
                 "2. Medium (30-60cm)\n"
                 "3. Large (60-90cm)\n"
                 "4. Very Large (>90cm)\n"
                 "0. Back to Orders page\n")

    while size not in {"1", "2", "3", "4", "0"}:
        size = input("Please enter a valid number: ")
    # Checking for valid input

    if size == "0":
        return
    else:
        mass(size,current_user)


def mass(size,current_user):
    weight = float(input("\nEnter the Weight of Your Package(kg): "))
    weight_rounded = round(weight, 2)  # Rounding up float value to 2 decimal places
    weight_confirmation = input(f"\nAre you sure the weight of your package is {weight_rounded}kg?\n"
                                "1. Yes\n"
                                "2. No\n"
                                "0. Back to Size Page\n")

    while weight_confirmation not in {"1", "2", "0"}:
        weight_confirmation = input("Please enter a valid number: ")
    # Checking for valid input

    if weight_confirmation == "1":
        shipping_type1(size, weight_rounded,current_user)
    elif weight_confirmation == "2":
        mass(size,current_user)
    else:
        new_order(current_user)


def shipping_type1(size,weight_rounded,current_user):
    shipping_type = input("\nAre you shipping internationally or locally?\n"
                          "1. International\n"
                          "2. Local\n"
                          "0. Back to Weight page\n")

    while shipping_type not in {"1", "2", "0"}:
        shipping_type = input("Please enter a valid number: ")
    # Checking for valid input

    if shipping_type == "1":
        international_middle_mile(size, weight_rounded, shipping_type,current_user)
    elif shipping_type == "2":
        local_middle_mile(size, weight_rounded, shipping_type,current_user)
    else:
        mass(size,current_user)


def international_middle_mile(size, weight_rounded, shipping_type,current_user):
    int_middle_mile_type = input("\nChoose the desired Type of Vehicle for Middle Mile Delivery: \n"
                                 "1. Land Shipping (Please Check Availability)\n"
                                 "2. Air Shipping\n"
                                 "3. Sea Shipping\n"
                                 "0. Back to Local/International Shipping page\n")

    while int_middle_mile_type not in {"1", "2", "3", "0"}:
        int_middle_mile_type = input("Please enter a valid number: ")
    # Checking for valid input

    if int_middle_mile_type == "0":
        shipping_type1(size,weight_rounded,current_user)
        
    elif int_middle_mile_type == "3":
            vehicle_input_middle = input("\nMiddle-Mile Delivery\n"
                                        "Please Choose the vehicle:\n"
                                        "1. Container Ship\n"
                                        "2. Cargo Ship\n"
                                        "3. Bulk Carrier\n"
                                        "4. Refrigerated Cargo Ship\n"
                                        "0. Back\n")
                                        
            while vehicle_input_middle not in {"1", "2", "3", "4", "0"}:
                vehicle_input_middle = input("Please enter a valid number: ")

        # Checking for valid input

            if vehicle_input_middle == "0":
                international_middle_mile(size, weight_rounded, shipping_type,current_user)
            else:
                last_mile(size, weight_rounded, shipping_type, int_middle_mile_type, vehicle_input_middle,current_user)

    elif int_middle_mile_type == "2":
        vehicle_input_middle = input("\nMiddle-Mile Delivery\n"
                                     "Please Choose the vehicle:\n"
                                     "1. Cargo Aircraft\n"
                                     "2. Passenger Aircraft\n"
                                     "3. Refrigerated Cargo Aircraft\n"
                                     "0. Back\n")

        while vehicle_input_middle not in {"1", "2", "3", "0"}:
            vehicle_input_middle = input("Please enter a valid number: ")
        # Checking for valid input

        if vehicle_input_middle == "0":
            international_middle_mile(size, weight_rounded, shipping_type,current_user)
        else:
            last_mile(size, weight_rounded, shipping_type, int_middle_mile_type, vehicle_input_middle,current_user)

    else:
        vehicle_input_middle = input("\nMiddle-Mile Delivery\n"
                                     "Please Choose the vehicle:\n"
                                     "1. Heavy-Duty Truck\n"
                                     "2. Reefer Truck\n"
                                     "0. Back\n")

        while vehicle_input_middle not in {"1", "2", "0"}:
            vehicle_input_middle = input("Please enter a valid number: ")
        # Checking for valid input

        if vehicle_input_middle == "0":
            international_middle_mile(size, weight_rounded, shipping_type,current_user)
        else:
            last_mile(size, weight_rounded, shipping_type, int_middle_mile_type, vehicle_input_middle,current_user)


def local_middle_mile(size, weight_rounded, shipping_type,current_user):
    loc_middle_mile_type = input("\nChoose the desired Type of Vehicle for Middle-Mile Delivery: \n"
                                 "1. Land Shipping\n"
                                 "2. Air Shipping\n"
                                 "3. Sea Shipping\n"
                                 "0. Back to Local/International Shipping page\n")
    while loc_middle_mile_type not in {"1", "2", "3", "0"}:
        loc_middle_mile_type = input("Please enter a valid number: ")
    # Checking for valid input

    if loc_middle_mile_type == "0":
        shipping_type1(size, weight_rounded,current_user)

    elif loc_middle_mile_type == "1":
        vehicle_input_middle = input("\nMiddle-Mile Delivery\n"
                                    "Please Choose the vehicle:\n"
                                    "1. Cargo Van\n"
                                    "2. Box Truck\n"
                                    "3. Light-Duty Truck\n"
                                    "4. Heavy-Duty Truck\n"
                                    "5. Refrigerated Van\n"
                                    "6. Reefer Truck\n"
                                    "0. Back\n")

        while vehicle_input_middle not in {"1", "2", "3", "4", "5", "6", "0"}:
            vehicle_input_middle = input("Please enter a valid number: ")
        # Checking for valid input

        if vehicle_input_middle == "0":
            local_middle_mile(size, weight_rounded, shipping_type,current_user)
        else:
            last_mile(size, weight_rounded, shipping_type, loc_middle_mile_type, vehicle_input_middle,current_user)

    elif loc_middle_mile_type == "2":
        vehicle_input_middle = input("\nMiddle-Mile Delivery\n"
                                     "Please Choose the vehicle:\n"
                                     "1. Cargo Aircraft\n"
                                     "2. Passenger Aircraft\n"
                                     "3. Refrigerated Cargo Aircraft\n"
                                     "0. Back\n")

        while vehicle_input_middle not in {"1", "2", "3", "0"}:
            vehicle_input_middle = input("Please enter a valid number: ")
        # Checking for valid input

        if vehicle_input_middle == "0":
            local_middle_mile(size, weight_rounded, shipping_type,current_user)
        else:
            last_mile(size, weight_rounded, shipping_type, loc_middle_mile_type, vehicle_input_middle,current_user)

    else:
        vehicle_input_middle = input("\nMiddle-Mile Delivery\n"
                                     "Please Choose the vehicle:\n"
                                     "1. Cargo Ship\n"
                                     "2. Barge\n"
                                     "3. Ferry\n"
                                     "4. High-Speed Vessel\n"
                                     "0. Back\n")

        while vehicle_input_middle not in {"1", "2", "3", "4", "0"}:
            vehicle_input_middle = input("Please enter a valid number: ")
        # Checking for valid input

        if vehicle_input_middle == "0":
            local_middle_mile(size, weight_rounded, shipping_type,current_user)
        else:
            last_mile(size, weight_rounded, shipping_type, loc_middle_mile_type, vehicle_input_middle,current_user)


def last_mile(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle,current_user):
    motorcycle = ""
    cargo_van = ""
    light_duty_truck = ""
    heavy_duty_truck = ""

    # Preparing variables to put in interface so that vehicles can only be picked based on suitable sizes
    if size in {"2", "3", "4"}:
        motorcycle = "(Unavailable for your parcel size)"
    if size == "4":
        cargo_van = "(Not available if your package is >300cm)"
    if size in {"2", "1"}:
        light_duty_truck = "(Unavailable for your parcel size)"
    if size in {"3", "2", "1"}:
        heavy_duty_truck = "(Unavailable for your parcel size)"

    vehicle_input_last = input(f"\nLast-Mile Delivery\n"
                               "Please Choose the vehicle:\n"
                               f"1. Motorcycle{motorcycle}\n"
                               f"2. Car{cargo_van}\n"
                               f"3. Cargo van{cargo_van}\n"
                               f"4. Light Duty Truck{light_duty_truck}\n"
                               f"5. Heavy Duty Truck{heavy_duty_truck}\n"
                               "0. Back to Middle-Mile Delivery Page\n")

    while vehicle_input_last not in {"1", "2", "3", "4", "5", "0"}:
        vehicle_input_last = input("Please enter a valid number: ")
    # Checking for valid input

    if vehicle_input_last == "0":
        if shipping_type == "1":
            international_middle_mile(size, weight_rounded, shipping_type, current_user)
        else:
            local_middle_mile(size, weight_rounded, shipping_type, current_user)
        
        
    else:
        address(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,current_user)


def address(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,current_user):
    def get_sender_details():
        return {
            "name": input("\nSender Name: "),
            "country": input("Sender Country: "),
            "city": input("Sender City: "),
            "address": input("Sender Address: "),
            "postal_code": input("Sender Postal Code: "),
            "phone": input("Sender Phone Number: ")
        }

    def get_receiver_details():
        return {
            "name": input("\nReceiver Name: "),
            "country": input("Receiver Country: "),
            "city": input("Receiver City: "),
            "address": input("Receiver Address: "),
            "postal_code": input("Receiver Postal Code: "),
            "phone": input("Receiver Phone Number: ")
        }

    sender_details = get_sender_details()
    receiver_details = get_receiver_details()

    def address_confirmation(sender_details, receiver_details):
        address_details = (f"\nSender: \n"
                           f"{sender_details['name']},\n"
                           f"{sender_details['address']}, {sender_details['postal_code']}, {sender_details['city']}, "
                           f"{sender_details['country']}.\n"
                           f"{sender_details['phone']}\n"
                           f"\nReceiver: \n"
                           f"{receiver_details['name']},\n"
                           f"{receiver_details['address']}, {receiver_details['postal_code']}, "
                           f"{receiver_details['city']}, {receiver_details['country']}.\n"
                           f"{receiver_details['phone']}\n")

        address_details_confirmation = input(f"\nPlease check the address details you have entered:\n"
                                             f"{address_details}\n"
                                             f"Are the address details correct?\n"
                                             f"1. Yes\n"
                                             f"2. No (edit details)\n"
                                             f"0. Back to Last-Mile Delivery Page\n")

        while address_details_confirmation not in {"1", "2", "0"}:
            address_details_confirmation = input("Please enter a valid number: ")
        # Checks for valid input

        if address_details_confirmation == "1":
            distance1(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,
                      sender_details, receiver_details, address_details,current_user)
        elif address_details_confirmation == "2":
            editing = input("\nEditing: \n"
                            "1. Sender Details\n"
                            "2. Receiver Details\n"
                            "3. All Details\n")

            while editing not in {"1", "2", "3"}:
                editing = input("Please enter a valid number: ")
            # Checks for valid input

            if editing == "1":
                sender_details = get_sender_details()
            elif editing == "2":
                receiver_details = get_receiver_details()
            else:
                sender_details = get_sender_details()
                receiver_details = get_receiver_details()

            address_confirmation(sender_details, receiver_details)
        else:
            last_mile(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle,current_user)

    address_confirmation(sender_details, receiver_details)


def distance1(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,
              sender_details, receiver_details, address_details,current_user):
    distance = float(input("\nPlease enter the distance of the delivery(km): "))
    distance_rounded = round(distance, 2)  # Round up float value into 2 decimal places
    distance_confirmation = input(f"\nAre you sure the distance of the delivery is {distance_rounded}km?\n"
                                  "1. Yes\n"
                                  "2. No\n"
                                  "0. Back to Address Page\n")

    while distance_confirmation not in {"1", "2", "0"}:
        distance_confirmation = input("Please enter a valid number: ")
    # Checks for valid input

    if distance_confirmation == "1":
        # Define price per kilometer for local and international delivery
        local_rate = 0.5  # Local rate per km
        international_rate = 1.0  # International rate per km

        # Calculate the price based on the delivery type
        if shipping_type == "2":
            price = distance_rounded * local_rate
        else:
            price = distance_rounded * international_rate

        price_rounded = round(price, 2)  # Round up float value into 2 decimal places
        print(f"\nThe total price for your delivery of {distance_rounded}km is RM{price_rounded}")
        price_confirmation = input("Proceed?\n"
                                   "1. Yes\n"
                                   "2. No(cancel order)\n"
                                   "0. Back(edit distance)\n")

        while price_confirmation not in {"1", "2", "0"}:
            price_confirmation = input("Please enter a valid number: ")
        # Checks for valid input

        if price_confirmation == "1":
            confirmation(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle,
                         vehicle_input_last, sender_details, receiver_details, address_details,
                         price_rounded,current_user)
        elif price_confirmation == "2":
            user(current_user)
        else:
            distance1(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,
                      sender_details, receiver_details, address_details,current_user)

    elif distance_confirmation == "2":
        distance1(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,
                  sender_details, receiver_details, address_details,current_user)
    else:
        address(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,current_user)


def confirmation(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,
                 sender_details, receiver_details, address_details, price_rounded,current_user):
    if size == "1":
        final_size = "Small (10-30cm)"
    elif size == "2":
        final_size = "Medium (30-60cm)"
    elif size == "3":
        final_size = "Large (60-90cm)"
    else:
        final_size = "Very Large (>90cm)"
    # Translating user input into text for saving

    if shipping_type == "1":
        final_shipping_type = "International"
    else:
        final_shipping_type = "Local"
    # Translating user input into text for saving

    if shipping_type == "1":
        if middle_mile_type == "1":
            if vehicle_input_middle == "1":
                final_vehicle_input_middle = "Heavy-Duty Truck"
            else:
                final_vehicle_input_middle = "Reefer Truck"

        elif middle_mile_type == "2":
            if vehicle_input_middle == "1":
                final_vehicle_input_middle = "Cargo Aircraft"
            elif vehicle_input_middle == "2":
                final_vehicle_input_middle = "Passenger Aircraft"
            else:
                final_vehicle_input_middle = "Refrigerated Cargo Aircraft"

        else:
            if vehicle_input_middle == "1":
                final_vehicle_input_middle = "Container Ship"
            elif vehicle_input_middle == "2":
                final_vehicle_input_middle = "Cargo Ship"
            elif vehicle_input_middle == "3":
                final_vehicle_input_middle = "Bulk Carrier"
            else:
                final_vehicle_input_middle = "Refrigerated Cargo Ship"

    else:
        if middle_mile_type == "1":
            if vehicle_input_middle == "1":
                final_vehicle_input_middle = "Cargo Van"
            elif vehicle_input_middle == "2":
                final_vehicle_input_middle = "Box Truck"
            elif vehicle_input_middle == "3":
                final_vehicle_input_middle = "Light-Duty Truck"
            elif vehicle_input_middle == "4":
                final_vehicle_input_middle = "Heavy-Duty Truck"
            elif vehicle_input_middle == "5":
                final_vehicle_input_middle = "Refrigerated Van"
            else:
                final_vehicle_input_middle = "Reefer Truck"

        elif middle_mile_type == "2":
            if vehicle_input_middle == "1":
                final_vehicle_input_middle = "Cargo Aircraft"
            elif vehicle_input_middle == "2":
                final_vehicle_input_middle = "Passenger Aircraft"
            else:
                final_vehicle_input_middle = "Refrigerated Cargo Aircraft"

        else:
            if vehicle_input_middle == "1":
                final_vehicle_input_middle = "Cargo Ship"
            elif vehicle_input_middle == "2":
                final_vehicle_input_middle = "Barge"
            elif vehicle_input_middle == "3":
                final_vehicle_input_middle = "Ferry"
            else:
                final_vehicle_input_middle = "High-Speed Vessel"
    # Translating user input into text for saving

    if vehicle_input_last == "1":
        final_vehicle_input_last = "Motorcycle"
    elif vehicle_input_last == "2":
        final_vehicle_input_last = "Car"
    elif vehicle_input_last == "3":
        final_vehicle_input_last = "Cargo van"
    elif vehicle_input_last == "4":
        final_vehicle_input_last = "Light Duty Truck"
    elif vehicle_input_last == "5":
        final_vehicle_input_last = "Heavy Duty Truck"
    else:
        final_vehicle_input_last = "Unknown"

    order_time = datetime.datetime.now()

    confirmation_slip = (f"Order Details:\n"
                         f"Created by: {current_user}\n"
                         f"Parcel Size: {final_size}\n"
                         f"Parcel Weight: {weight_rounded}kg\n"
                         f"Local/International: {final_shipping_type}\n"
                         f"Middle-Mile Delivery Vehicle: {final_vehicle_input_middle}\n"
                         f"Last-Mile Delivery Vehicle: {final_vehicle_input_last}\n"
                         f"\nAddress Details"
                         f"{address_details}\n"
                         f"Price :RM{price_rounded}\n"
                         f"Order Created: {order_time}\n")
    # Variable to store all order details

    print(confirmation_slip)
    order_confirmation = input("\n\nPlease check the order details.\n"
                               "1. Proceed to payment\n"
                               "2. Cancel(Back to main page)\n"
                               "0. Back to Distance Page\n")

    while order_confirmation not in {"1", "2", "0"}:
        order_confirmation = input("Please enter a valid number: ")
    # Checks for valid user input

    if order_confirmation == "1":
        payment_method(price_rounded, confirmation_slip,current_user)
    elif order_confirmation == "2":
        user(current_user)
    else:
        distance1(size, weight_rounded, shipping_type, middle_mile_type, vehicle_input_middle, vehicle_input_last,
                  sender_details, receiver_details, address_details,current_user)


def payment_method(price_rounded, confirmation_slip,current_user):
    payment_choice = input(f"\nTotal Payment: RM{price_rounded}\n"
                           "Select Payment Method:\n"
                           "1. Credit Card\n"
                           "2. Debit Card\n"
                           "3. PayPal\n"
                           "4. Cash on Delivery\n"
                           "0. Back to confirmation page\n")

    while payment_choice not in {"1", "2", "3", "4", "0"}:
        payment_choice = input("Please enter a valid number: ")
    # Checks for valid input
    print("\nPayment method selected successfully!\n"
          "Directing you to payment portal\n")
    save_order_to_file(confirmation_slip,current_user)


def save_order_to_file(confirmation_slip, current_user):
    folder_path = get_file_path('Orders')
    file_name2 = 'all order list.txt'
    file_path2 = os.path.join(folder_path, file_name2)

    os.makedirs(folder_path, exist_ok=True)
    
    saving_counter = 1
    if os.path.exists(file_path2):
        with open(file_path2, 'r') as f:
            for line in f:
                if line.startswith(current_user):
                    try:
                        order_number = int(line.strip().split('-')[-1])
                        saving_counter = max(saving_counter, order_number + 1)
                    except (ValueError, IndexError):
                        continue

    file_name = f'order-{current_user}-{saving_counter}.txt'
    file_path = os.path.join(folder_path, file_name)

    with open(file_path, 'w') as f:
        f.write(f"{confirmation_slip}")

    with open(file_path2, 'a') as f:
        f.write(f"{current_user}-{saving_counter}\n")

    update_order_tracking(current_user, saving_counter, "Order Placed", "10")

    print("Order Created!\n"
          f"Order Number: {saving_counter}\n"
          "Directing you back to Main Page...\n")
    user(current_user)


def view_order(current_user):
    reading_counter = 0
    folder_path = get_file_path('Orders')
    file_name2 = 'all order list.txt'
    file_path2 = os.path.join(folder_path, file_name2)
    file_name = f'order-{current_user}-{str(reading_counter)}.txt'
    file_path = os.path.join(folder_path, file_name)
    order_list = []

    while True:
        # Check if the order list file exists
        if os.path.exists(file_path2):
            with open(file_path2, 'r') as f:
                for line in f:  # Loops for all lines in the file
                    # Find matching usernames
                    if line.startswith(current_user):
                        try:
                            order_number = int(line.strip().split('-')[-1])
                            #  .strip() removes trailing characters such as '\n', .split(-) splits the string apart
                            # where '-' is in between into elements in a tuple

                            order_list.append(order_number)  # Appends the order numbers into a list

                        except (ValueError, IndexError):
                            continue  # Handle the error and skip this line if it's not a valid order number

            # If no orders are found for the user
            if len(order_list) == 0:
                print("You have not created any orders, returning you to main menu...\n")
                user(current_user)

        else:
            # If the order list file doesn't exist
            print("You have not created any orders, returning you to main menu...\n")
            user(current_user)

        print(f"\nThe available orders are: {order_list}")
        reading_input = input("Please enter the number of the order you want to see.\n"
                              "Or type '0' to return to the main menu: \n")
        reading_counter = int(reading_input)

        # Update file name based on input
        file_name = f'order-{current_user}-{str(reading_counter)}.txt'
        file_path = os.path.join(folder_path, file_name)

        if reading_counter == 0:
            user(current_user)

        elif reading_counter not in order_list:
            # Handle invalid order numbers
            print(f"Order {reading_input} is not available or has been deleted.\n")
            continue

        elif reading_counter in order_list:
            try:
                with open(file_path, 'r') as f:
                    contents = f.read()
                
                tracking_info = get_tracking_info(current_user, reading_counter)
                
                print(f"\nOrder {reading_input}\n"
                      f"{contents}\n"
                      f"Status: {tracking_info['status']}\n"
                      f"Progress: {tracking_info['progress']}%\n"
                      f"ETA: {tracking_info['eta']}\n")

            except FileNotFoundError:
                print(f"Order {reading_counter} does not exist.")

        next_action = input("\nWhat would you like to do?\n"
                            "1. View another order\n"
                            "0. Return to the main menu\n"
                            "000. Delete this order\n")

        while next_action not in {"1", "0", "000"}:
            next_action = input("Please enter a valid number: ")
        # Checks for valid input

        if next_action == "000":
            def deleting_file():
                line_number = 0  # Track the line number of the order in the list file
                lines = []  # Store all lines in the file

                # Read all lines from file_path2
                with open(file_path2, 'r') as f:
                    lines = f.readlines()

                # Filter out the line corresponding to the order to be deleted
                lines_to_keep = []
                for element_number, line in enumerate(lines, start=1):
                    if line != f"{current_user}-{reading_counter}\n":
                        lines_to_keep.append(line)
                    else:
                        line_number = element_number  # Record the line number for delete

                # Rewrite the order list file without the deleted order
                if line_number != 0:
                    with open(file_path2, 'w') as f:  # Open in write mode to overwrite
                        f.writelines(lines_to_keep)  # Write back only the lines we want to keep

                    print(f"\nOrder {reading_counter} has been deleted from the order list.")

                # Now remove the actual order file
                try:
                    os.remove(file_path)  # Remove the order file itself
                    view_order(current_user)

                except FileNotFoundError:
                    print(f"\nOrder {reading_counter} file was not found. Marking as deleted.\n")
                    view_order(current_user)

            deleting_file()

        elif next_action == "1":
            view_order(current_user)
        elif next_action == "0":
            return


def feedback(current_user):
    category = ""
    print("\nWelcome to the Feedback Centre!")
    print("We value your feedback to improve our service.")
    feedback_types = input("1. Service Quality\n"
                           "2. Pricing\n"
                           "3. Delivery Experience\n"
                           "4. Other\n"
                           "0. Back to main menu\n")

    while feedback_types not in {"1", "2", "3", "4", "0"}:
        feedback_types = input("Please enter a valid number: ")

    if feedback_types == "0":
        return
    elif feedback_types == "1":
        category = "Service Quality"
    elif feedback_types == "2":
        category = "Pricing"
    elif feedback_types == "3":
        category = "Delivery Experiences"
    elif feedback_types == "4":
        category = "Other"
    
    user_feedback = input(f"\nPlease enter your feedback: \n")

    feedback_confirmation = input("\nDo you want to submit this feedback? \n"
                                  "1. Yes\n"
                                  "2. No\n")
    while feedback_confirmation not in {"1", "2"}:
        feedback_confirmation = input("Please enter a valid number: ")

    if feedback_confirmation == "1":
        save_feedback(category, user_feedback)
        print("\nThank you for your feedback! It has been submitted successfully.\n"
              "Directing you back to main menu...\n")
    else:
        print("\nFeedback submission cancelled.\n")
    


def save_feedback(category, user_feedback):
    feedback_folder = get_file_path('feedback')
    os.makedirs(feedback_folder, exist_ok=True)
    feedback_file = os.path.join(feedback_folder, "feedback.txt")

    with open(feedback_file, "a") as file:
        file.write(f"Category: {category}\n")
        file.write(f"Feedback: {user_feedback}\n")
        file.write("\n" * 3)


def help_center(current_user):
    print("\nWelcome to the Help Center!\n"
          "Please select a topic to get more information:")

    help_input = input("\n1. How to Create an Order\n"
                       "2. How to Manage Your Orders\n"
                       "3. Payment Methods Information\n"
                       "4. Delivery Tracking Assistance\n"
                       "5. Contact Customer Support\n"
                       "0. Exit Help Center\n"
                       "\nEnter the number corresponding to your issue: \n")

    while help_input not in {"1", "2", "3", "4", "5", "0"}:
        help_input = input("Please enter a valid number: ")

    # Provide help based on the selected topic
    if help_input == "1":
        help_input2 = input("\nTo create an order, go to the main menu and select 'Create New Order'. Follow "
                            "the prompts to input package details.\n"
                            "1. Create New Order Now\n"
                            "0. Back to help centre\n")

        while help_input2 not in {"1", "0"}:
            help_input2 = input("Please enter a valid number: ")

        if help_input2 == "1":
            new_order(current_user)
        else:
            help_center(current_user)

    elif help_input == "2":
        help_input2 = input("\nTo manage your orders, go to the main menu and select 'Manage Orders'. You can "
                            "view or delete existing orders.\n"
                            "1. Manage Orders Now\n"
                            "0. Back to help centre\n")
        while help_input2 not in {"1", "0"}:
            help_input2 = input("Please enter a valid number: ")

        if help_input2 == "1":
            view_order(current_user)
        else:
            help_center(current_user)

    elif help_input == "3":
        input("\nWe accept the following payment methods: Credit Card, Debit Card, PayPal, and Cash on "
              "Delivery.\nPress Enter to return to the Help Center.\n")
        help_center(current_user)
    elif help_input == "4":
        input("\nTo track your delivery, please use the tracking link provided in your confirmation "
              "email.\nPress Enter to return to the Help Center.\n")
        help_center(current_user)
    elif help_input == "5":
        input("\nFor further assistance, contact our customer support at support@example.com or call"
              " +123-456-7890.\nPress Enter to return to the Help Center.\n")
        help_center(current_user)
    elif help_input == "0":
        return


if __name__ == "__main__":
    user("Abdul")
