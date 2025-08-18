from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.infrastructure.db.base import Base

class Booking(Base):
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, nullable=False)
    customer_id = Column(Integer, nullable=False)
    tour_id = Column(Integer, ForeignKey('tours.id'), nullable=False)
    departure_id = Column(Integer, ForeignKey('departures.id'), nullable=False)
    travel_date = Column(String, nullable=False)
    pax_adult = Column(Integer, default=0)
    pax_child = Column(Integer, default=0)
    status = Column(String, nullable=False)  # e.g., quote, hold, pending_payment, confirmed, canceled
    price_total = Column(String, nullable=False)  # Consider using a Money type in the future
    currency = Column(String, nullable=False)
    promo_code = Column(String, nullable=True)
    created_by = Column(Integer, nullable=False)  # User ID of the creator
    notes = Column(String, nullable=True)

    tour = relationship("Tour", back_populates="bookings")
    departure = relationship("Departure", back_populates="bookings")