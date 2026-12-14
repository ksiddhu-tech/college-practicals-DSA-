class FlightReservationSystem:

    def __init__(self):
        self.flights = {
            "AI101": {"destination": "Delhi", "seats": 5},
            "AI102": {"destination": "Mumbai", "seats": 5},
            "AI103": {"destination": "Bangalore", "seats": 5}
        }
        self.bookings = {}

    def display_flights(self):
        print("\n===== AVAILABLE FLIGHTS =====")

        for flight_no, details in self.flights.items():
            print(
                f"{flight_no} | "
                f"Destination: {details['destination']} | "
                f"Available Seats: {details['seats']}"
            )

    def book_ticket(self):
        name = input("Enter Passenger Name: ")
        flight_no = input("Enter Flight Number: ")

        if flight_no not in self.flights:
            print("Invalid Flight Number!")
            return

        if self.flights[flight_no]["seats"] > 0:
            self.bookings[name] = flight_no
            self.flights[flight_no]["seats"] -= 1

            print("\nTicket Booked Successfully!")
            print("Passenger:", name)
            print("Flight:", flight_no)

        else:
            print("Sorry! No Seats Available.")

    def cancel_ticket(self):
        name = input("Enter Passenger Name: ")

        if name in self.bookings:
            flight_no = self.bookings[name]

            self.flights[flight_no]["seats"] += 1
            del self.bookings[name]

            print("Ticket Cancelled Successfully!")

        else:
            print("Booking Not Found!")

    def search_booking(self):
        name = input("Enter Passenger Name: ")

        if name in self.bookings:
            print("\nBooking Found")
            print("Passenger:", name)
            print("Flight:", self.bookings[name])

        else:
            print("No Booking Found!")

    def display_bookings(self):
        print("\n===== PASSENGER BOOKINGS =====")

        if not self.bookings:
            print("No Bookings Available")
            return

        for name, flight in self.bookings.items():
            print(f"Passenger: {name} | Flight: {flight}")


# Main Program
system = FlightReservationSystem()

while True:
    print("\n===== FLIGHT RESERVATION SYSTEM =====")
    print("1. Display Flights")
    print("2. Book Ticket")
    print("3. Cancel Ticket")
    print("4. Search Booking")
    print("5. Display All Bookings")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        system.display_flights()

    elif choice == "2":
        system.book_ticket()

    elif choice == "3":
        system.cancel_ticket()

    elif choice == "4":
        system.search_booking()

    elif choice == "5":
        system.display_bookings()

    elif choice == "6":
        print("Thank You For Using Flight Reservation System")
        break

    else:
        print("Invalid Choice!")