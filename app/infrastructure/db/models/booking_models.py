from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import relationship
from app.infrastructure.db.base import Base

class Booking(Base):
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, nullable=False)
    customer_id = Column(Integer, nullable=False)
    tour_id = Column(Integer, ForeignKey('tours.id'), nullable=False)
    departure_id = Column(Integer, ForeignKey('departures.id'), nullable=False)
    travel_date = Column(DateTime, nullable=False)
    pax_adult = Column(Integer, nullable=False)
    pax_child = Column(Integer, nullable=False)
    status = Column(String, nullable=False)  # e.g., quote, hold, pending_payment, confirmed, canceled
    price_total = Column(Numeric(10, 2), nullable=False)
    currency = Column(String(3), nullable=False)  # ISO 4217 currency code
    promo_code = Column(String, nullable=True)
    created_by = Column(Integer, nullable=False)  # User ID of the creator
    notes = Column(String, nullable=True)

    tour = relationship("Tour", back_populates="bookings")
    departure = relationship("Departure", back_populates="bookings")