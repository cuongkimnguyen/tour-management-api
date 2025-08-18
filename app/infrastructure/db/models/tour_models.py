from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric
from sqlalchemy.orm import relationship
from app.infrastructure.db.base import Base

class Tour(Base):
    __tablename__ = 'tours'

    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey('organizations.id'), nullable=False)
    title = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    duration_days = Column(Integer, nullable=False)
    description = Column(String, nullable=True)
    schedule_type = Column(String, nullable=False)
    lead_time_min_hours = Column(Integer, nullable=False)
    min_group_size = Column(Integer, nullable=False)
    max_group_size = Column(Integer, nullable=False)
    status = Column(String, nullable=False)

    departures = relationship("Departure", back_populates="tour")

class Departure(Base):
    __tablename__ = 'departures'

    id = Column(Integer, primary_key=True, index=True)
    tour_id = Column(Integer, ForeignKey('tours.id'), nullable=False)
    start_at = Column(DateTime, nullable=False)
    end_at = Column(DateTime, nullable=False)
    capacity = Column(Integer, nullable=False)
    seats_reserved = Column(Integer, default=0)
    price_base = Column(Numeric(10, 2), nullable=False)
    currency = Column(String, nullable=False)
    status = Column(String, nullable=False)

    tour = relationship("Tour", back_populates="departures")