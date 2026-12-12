"""Reserve rooms while rejecting overlapping time intervals."""


class RoomBooking:
    """Store room reservations using half-open numeric time intervals."""

    def __init__(self):
        self.bookings = {}

    def reserve(self, room: str, start: float, end: float, owner: str) -> None:
        """Reserve [start, end); adjacent bookings are allowed."""
        if not room.strip() or not owner.strip():
            raise ValueError("room and owner are required")
        if start >= end:
            raise ValueError("start must precede end")
        for old_start, old_end, _ in self.bookings.get(room, []):
            if start < old_end and old_start < end:
                raise ValueError("room is already booked")
        self.bookings.setdefault(room, []).append((start, end, owner))


if __name__ == "__main__":
    booking = RoomBooking()
    booking.reserve("Lab A", 9, 10, "Asha")
    print(booking.bookings)
