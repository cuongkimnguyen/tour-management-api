from app.domain.bookings.entities import Booking

class BookingPolicy:
    @staticmethod
    def validate_booking(booking: Booking):
        if booking.pax_adult < 1:
            raise ValueError("At least one adult must be included in the booking.")
        if booking.pax_child < 0:
            raise ValueError("Number of children cannot be negative.")
        # Additional validation rules can be added here

    @staticmethod
    def is_booking_confirmable(booking: Booking):
        return booking.status in ['quote', 'hold'] and booking.price_total > 0

    @staticmethod
    def can_cancel_booking(booking: Booking):
        return booking.status in ['quote', 'hold']