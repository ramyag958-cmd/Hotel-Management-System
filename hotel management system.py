class HotelRoom:
    def __init__(self, room_no, room_type, price):
        self.room_no = room_no
        self.room_type = room_type
        self.price = price
        self.is_booked = False

    def display_room(self):
        status = "Booked" if self.is_booked else "Available"
        print(f"Room No: {self.room_no}")
        print(f"Type: {self.room_type}")
        print(f"Price: ₹{self.price}")
        print(f"Status: {status}")
        print("-" * 30)


class Hotel:
    def __init__(self):
        self.rooms = [
            HotelRoom(101, "Single", 1000),
            HotelRoom(102, "Double", 2000),
            HotelRoom(103, "Deluxe", 3000)
        ]

    def view_rooms(self):
        for room in self.rooms:
            room.display_room()

    def book_room(self):
        room_no = int(input("Enter Room Number: "))

        for room in self.rooms:
            if room.room_no == room_no:
                if not room.is_booked:
                    room.is_booked = True
                    print("Room booked successfully!")
                else:
                    print("Room is already booked.")
                return

        print("Room not found.")

    def checkout_room(self):
        room_no = int(input("Enter Room Number: "))

        for room in self.rooms:
            if room.room_no == room_no:
                if room.is_booked:
                    room.is_booked = False
                    print("Checkout successful!")
                else:
                    print("Room is already available.")
                return

        print("Room not found.")


hotel = Hotel()

while True:
    print("\n===== HOTEL MANAGEMENT SYSTEM =====")
    print("1. View Rooms")
    print("2. Book Room")
    print("3. Checkout Room")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hotel.view_rooms()

    elif choice == "2":
        hotel.book_room()

    elif choice == "3":
        hotel.checkout_room()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
