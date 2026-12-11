"""Reserve rooms while rejecting overlapping time intervals.

Run this module directly to see a small example.
"""

class RoomBooking:
    def __init__(self):
        self.bookings = {}

    def reserve(self, room, start, end, owner):
        if start >= end:
            raise ValueError('start must precede end')
        for old_start, old_end, _ in self.bookings.get(room, []):
            if start < old_end and old_start < end:
                raise ValueError('room is already booked')
        self.bookings.setdefault(room, []).append((start, end, owner))


if __name__ == "__main__":
    print(booking = RoomBooking(); booking.reserve('Lab A', 9, 10, 'Asha'))
