# Delivery Management System

A Python-based delivery and logistics management system with role-based access for Admins, Drivers, and Users.

## Features

- **User Authentication**: Secure login and registration with SHA-256 password hashing
- **Role-Based Access**: Three user types - Admin, Driver, and User
- **Vehicle Management**: View, add, delete, and search delivery vehicles
- **Driver Management**: Manage driver profiles and assign orders
- **Order Management**: Create and track delivery orders
- **Feedback System**: Users can submit and view feedback
- **Activity Logging**: Comprehensive audit trail of all system activities

## Project Structure

```
.
├── Main Menu(compiled code).py   # Entry point with auth & menu logic
├── AdminInterface.py              # Admin dashboard and management
├── DriverInterface.py             # Driver interface for tasks
├── UserInterface.py               # User interface for orders
├── UserDetails.txt                # User credentials (hashed passwords)
├── vehicles.txt                   # Vehicle fleet data
├── DriverProfile.txt              # Driver profiles
├── Orders/                        # Order files
│   ├── order-*.txt              # Individual order details
│   └── all order list.txt        # List of all orders
├── order_tracking.txt             # Order status tracking
├── activity_log.txt               # System activity logs
├── feedback/                      # User feedback files
│   └── feedback.txt              # Feedback records
└── README.md                     # This file
```

## Requirements

- Python 3.x
- No external dependencies (uses standard library only)

## Setup

1. Ensure Python 3 is installed:
   ```bash
   python --version
   ```

2. Navigate to the project directory:
   ```bash
   cd "path/to/project"
   ```

3. Run the application:
   ```bash
   python "Main Menu(compiled code).py"
   ```

## Default Credentials

| Username | Password      | Role   |
|----------|---------------|--------|
| Admin01  | Admin01Password | Admin  |
| Kenn     | 123456        | Driver |
| Siti     | 123456        | Driver |
| Han      | 123456        | User   |
| Nico     | 123456        | User   |

All users other than Admin01 use the password: **123456**

## How to Use

### Admin
1. Login with Admin01 / Admin01Password
2. **User Management**: View all registered users, add new users, delete users
3. **Driver Management**: View all drivers, add driver profiles, update driver profiles, assign orders to drivers
4. **Vehicle Management**: View all vehicles, add new vehicles, delete vehicles, search vehicles
5. **Order Management**: View all orders, update order status (Order Placed, Processing, Shipped, Out for Delivery, Delivered)
6. **Feedbacks**: View all user-submitted feedback

### Driver
1. Login with driver credentials (e.g., Kenn / 123456)
2. **View Assigned Orders**: See orders assigned by admin (displays order ID and loads full order details from file)
3. **View My Profile**: See driver profile details
4. **Update My Status**: Change availability (Yes/No)
5. **View Routes**: See available delivery routes
6. **Calculate Turnaround Time**: Calculate estimated delivery time based on route and stopover time

### User
1. Login with user credentials (e.g., Nico / 123456)
2. **Create New Order**: Enter package details (size, weight, sender/receiver addresses, delivery type, etc.)
3. **Manage Orders**: View existing orders, track order status, or delete orders
4. **Feedback Centre**: Submit feedback about the service
5. **Help Centre**: Get help with system usage
6. **Exit**: Log out and return to main menu

## Menu Structure

### Admin Portal
```
=== ADMIN PORTAL ===
1. User Management
2. Driver Management
3. Vehicle Management
4. Order Management
5. Feedbacks
6. Exit
```

### Driver Portal
```
=== DRIVER PORTAL (username) ===
1. View Assigned Orders
2. View My Profile
3. Update My Status
4. View Routes
5. Calculate Turnaround Time
6. Exit
```

### User Portal
```
=== USER PORTAL (username) ===
1. Create New Order
2. Manage Orders
3. Feedback Centre
4. Help Centre
5. Exit
```

## Data Files Format

### UserDetails.txt
```
username,hashed_password,role
```
Example:
```
Admin01,9d9ed25b8541d66977ed245a12b32e3949e53e05241dd10a7655a43471675f63,Admin
Kenn,8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92,driver
```

### vehicles.txt
```
vehicle_id,plate_number,model,type,status
```
Example:
```
V001,ABC-1234,Toyota Hilux,Pickup,Available
V002,DEF-5678,Hino Lorry,Lorry,Available
```

### DriverProfile.txt
```
name: {'Name': '...', 'Contact': '...', 'Address': '...', 'License': '...', 'Health Report': '...', 'Availability': '...', 'Shipment': [{'Order ID': '...', 'Assigned On': '...'}]}
```

### Orders/order-username-n.txt
```
Order Details:
Created by: username
Parcel Size: ...
Parcel Weight: ...
Local/International: ...
...

Address Details
Sender: ...
Receiver: ...

Price :RM...
Order Created: ...
```

### all order list.txt
```
username-ordernumber
```

### order_tracking.txt
```
username-ordernumber,Status:status,Progress:percentage
```
Example:
```
Nico-1,Status:Out for Delivery,Progress:75
Han-1,Status:Processing,Progress:25
```

### activity_log.txt
```
[timestamp] username: action
```
Example:
```
[2026-03-06 08:00:00] Admin01: Logged in
[2026-03-06 09:00:00] Kenn: Viewed assigned orders
```

### feedback/feedback.txt
```
Category: ...
Feedback: ...
```

## Limitations

- **Storage**: Text-based file storage (no database) - limited scalability
- **Security**: Password hashing only (SHA-256), no encryption for stored data
- **Concurrency**: No handling for concurrent user access
- **Validation**: Manual input validation only
- **Testing**: No automated test suite
- **Backup**: No built-in backup/restore functionality

## Purpose

This project is for educational purposes.
