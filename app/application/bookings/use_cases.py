from app.domain.bookings.entities import Booking
from app.domain.bookings.repositories import IBookingRepository

class CreateQuote:
    def __init__(self, booking_repo: IBookingRepository):
        self.booking_repo = booking_repo

    def execute(self, org_id: int, customer_id: int, tour_id: int, departure_id: int, travel_date: str, pax_adult: int, pax_child: int, promo_code: str = None):
        booking = Booking(
            org_id=org_id,
            customer_id=customer_id,
            tour_id=tour_id,
            departure_id=departure_id,
            travel_date=travel_date,
            pax_adult=pax_adult,
            pax_child=pax_child,
            status='quote',
            price_total=0,  # This should be calculated based on the tour and departure details
            currency='USD',  # Default currency, should be dynamic based on the tour
            promo_code=promo_code,
            created_by=None,  # This should be set to the user creating the quote
            notes=None
        )
        return self.booking_repo.create(booking)

class HoldSeats:
    def __init__(self, booking_repo: IBookingRepository):
        self.booking_repo = booking_repo

    def execute(self, booking_id: int, minutes: int = 30):
        booking = self.booking_repo.get(booking_id)
        if booking and booking.status == 'quote':
            # Logic to hold seats for the specified duration
            booking.status = 'hold'
            # Update the booking in the repository
            self.booking_repo.update(booking)
            return booking
        raise Exception("Booking not found or cannot be held.")

class ConfirmPayment:
    def __init__(self, booking_repo: IBookingRepository):
        self.booking_repo = booking_repo

    def execute(self, booking_id: int, amount: float, currency: str, provider: str, tx_ref: str):
        booking = self.booking_repo.get(booking_id)
        if booking and booking.status == 'hold':
            booking.status = 'confirmed'
            booking.price_total = amount
            # Logic to process payment with the provider
            self.booking_repo.update(booking)
            return booking
        raise Exception("Booking not found or cannot be confirmed.")