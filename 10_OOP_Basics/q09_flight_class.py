# 9. Create a Flight class with seat booking functionality.


class Flight:
    def __init__(self, flight_no: str, destination: str, total_seats: int):
        self.flight_no = flight_no
        self.destination = destination
        self.total_seats = total_seats
        self.booked_seats = 0

    def available_seats(self) -> int:
        return self.total_seats - self.booked_seats

    def book_seat(self, count: int = 1) -> None:
        if count <= 0:
            print("Number of seats must be positive.")
        elif count <= self.available_seats():
            self.booked_seats += count
            print(f"Booked {count} seat(s) on {self.flight_no} to {self.destination}.")
            print(f"Seats remaining: {self.available_seats()}")
        else:
            print(f"Cannot book {count} seat(s). Only {self.available_seats()} available.")


if __name__ == "__main__":
    flight = Flight("AI-202", "Mumbai", 5)
    flight.book_seat(2)
    flight.book_seat(3)
    flight.book_seat(1)
