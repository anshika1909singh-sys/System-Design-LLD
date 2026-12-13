"""
Create a class Movie with the following 

Attributes:
movie_name --> name of the movie
total_seats --> total number of seats in the movie theater
ticket_price --> price of a single ticket
booked_seats --> starts at 0


Methods:
book_ticket(num_tickets) - books the given number of tickets. It enough seats are available, confirm the booking and show the total amount to pay. If not, show "Sorry, not enough seats available.

show_status()- displays movie name, seats available, and seats booked so far.
"""

class Movie:
    def __init__(self, movie_name: str, total_seats: int, ticket_price: float):
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.ticket_price = ticket_price
        self.booked_seats = 0
        
    def book_ticket(self, num_tickets: int) -> None:
        if num_tickets <= self.total_seats - self.booked_seats:
            self.booked_seats += num_tickets
            total_amount = num_tickets * self.ticket_price
            print(f"Booking confirmed for {num_tickets} tickets. Total amount to pay: ${total_amount}")
        else:
            print("Sorry, not enough seats available.")

    def show_status(self) -> None:
        available_seats = self.total_seats - self.booked_seats
        print(f"Movie Name: {self.movie_name}")
        print(f"Seats Available: {available_seats}")
        print(f"Seats Booked: {self.booked_seats}")    

movie1 = Movie("Inception", 100, 100.0)
movie1.book_ticket(5)
movie1.show_status()

movie1.book_ticket(200) # Should show "Sorry, not enough seats available."