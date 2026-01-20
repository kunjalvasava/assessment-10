class Flight:
    def __init__(self,seats):
        self.seats = seats\
        
    def book_seat(self):
        if self.seats > 0:
            print("Seat booked. Ramaining :", self.seats)
        else:
            print("No seats avialable")

f = Flight(2)
f.book_seat()
f.book_seat()
f.book_seat()                    