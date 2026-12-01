
from admin import Admin
from bus_system import BusSystem


bus_system = BusSystem()
admin = Admin("admin", "1234")


def admin_menu():
    while True:
        print("\n===== ADMIN MENU =====")
        print("1. Add Bus")
        print("2. View All Buses")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            number = input("Enter Bus Number: ")
            route = input("Enter Bus Route: ")

            try:
                seats = int(input("Enter Total Seats: "))
                bus_system.add_bus(number, route, seats)
            except ValueError:
                print("Please enter a valid seat number!")

        elif choice == "2":
            bus_system.show_buses()

        elif choice == "3":
            print("Admin logout successfully!")
            break

        else:
            print("Invalid choice! Please try again.")


def user_menu():
    while True:
        print("\n===== BANGLADESH BUS TICKET BOOKING SYSTEM =====")
        print("1. Admin Login")
        print("2. Book Ticket")
        print("3. View Buses")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter Admin Username: ")
            password = input("Enter Admin Password: ")

            if admin.login(username, password):
                print("Login Successful!")
                admin_menu()
            else:
                print("Invalid Username or Password!")

        elif choice == "2":
            name = input("Enter Passenger Name: ")
            phone = input("Enter Passenger Phone: ")
            bus_number = input("Enter Bus Number: ")

            bus_system.book_ticket(bus_number, name, phone)

        elif choice == "3":
            bus_system.show_buses()

        elif choice == "4":
            print("Thank you for using our Bus Ticket Booking System!")
            break

        else:
            print("Invalid choice! Please try again.")


bus_system.add_bus("B101", "Dhaka-Coxs Bazar", 40)
bus_system.add_bus("B102", "Dhaka-Sylhet", 35)
bus_system.add_bus("B103", "Dhaka-Rajshahi", 30)
user_menu()
