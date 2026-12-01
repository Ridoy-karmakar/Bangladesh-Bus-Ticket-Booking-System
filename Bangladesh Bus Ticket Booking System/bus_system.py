
from bus import Bus
from passenger import Passenger


class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []
        self.fare = 500

    def add_bus(self, number, route, seats):
        for bus in self.buses:
            if bus.number == number:
                print("Bus already exists!")
                return

        if seats <= 0:
            print("Seats must be greater than zero!")
            return

        bus = Bus(number, route, seats)
        self.buses.append(bus)
        print("Bus added successfully!")

    def book_ticket(self, bus_number, name, phone):
        for bus in self.buses:
            if bus.number == bus_number:
                if bus.book_seat():
                    passenger = Passenger(name, phone, bus)
                    self.passengers.append(passenger)

                    print("\nTicket Booked Successfully!")
                    print("Passenger Name :", name)
                    print("Phone          :", phone)
                    print("Bus Number     :", bus.number)
                    print("Route          :", bus.route)
                    print("Fare           : Tk", self.fare)
                    print("Seat Booked    :", bus.booked_seats)
                    print("Seats Left     :", bus.available_seats())
                    return
                else:
                    print("Sorry! No seats available.")
                    return

        print("Bus not found!")

    def show_buses(self):
        if not self.buses:
            print("No buses available!")
            return

        print("\n----------- Bus List -----------")
        print("Number\tRoute\t\tTotal\tBooked\tAvailable")

        for bus in self.buses:
            print(
                f"{bus.number}\t{bus.route}\t"
                f"{bus.total_seats}\t{bus.booked_seats}\t"
                f"{bus.available_seats()}"
            )
