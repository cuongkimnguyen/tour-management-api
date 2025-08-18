from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.infrastructure.db.base import Base

class Tour(Base):
    __tablename__ = 'tours'

    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey('organizations.id'), nullable=False)
    title = Column(String, index=True)
    destination = Column(String)
    duration_days = Column(Integer)
    description = Column(String)
    schedule_type = Column(String)
    lead_time_min_hours = Column(Integer)
    min_group_size = Column(Integer)
    max_group_size = Column(Integer)
    status = Column(String)

    departures = relationship("Departure", back_populates="tour")

class Departure(Base):
    __tablename__ = 'departures'

    id = Column(Integer, primary_key=True, index=True)
    tour_id = Column(Integer, ForeignKey('tours.id'), nullable=False)
    start_at = Column(String)
    end_at = Column(String)
    capacity = Column(Integer)
    seats_reserved = Column(Integer)
    price_base = Column(Integer)
    currency = Column(String)
    status = Column(String)

    tour = relationship("Tour", back_populates="departures")

class RecurrenceRule(Base):
    __tablename__ = 'recurrence_rules'

    id = Column(Integer, primary_key=True, index=True)
    tour_id = Column(Integer, ForeignKey('tours.id'), nullable=False)
    rrule = Column(String)
    default_start_time = Column(String)
    season_price_json = Column(String)
    active = Column(Integer)

class RecurrenceException(Base):
    __tablename__ = 'recurrence_exceptions'

    id = Column(Integer, primary_key=True, index=True)
    tour_id = Column(Integer, ForeignKey('tours.id'), nullable=False)
    date = Column(String)
    type = Column(String)  # BLACKOUT or EXTRA
    override_capacity = Column(Integer)
    override_price = Column(Integer)
    notes = Column(String)

class Promotion(Base):
    __tablename__ = 'promotions'

    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey('organizations.id'), nullable=False)
    code = Column(String)
    type = Column(String)
    value = Column(Integer)
    start_at = Column(String)
    end_at = Column(String)