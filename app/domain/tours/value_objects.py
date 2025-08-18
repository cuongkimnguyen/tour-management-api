from pydantic import BaseModel, constr
from decimal import Decimal
from typing import Literal

class Money(BaseModel):
    amount: Decimal
    currency: constr(min_length=3, max_length=3)  # ISO 4217 currency code

class DateRange(BaseModel):
    start_date: str  # Format: YYYY-MM-DD
    end_date: str    # Format: YYYY-MM-DD

class RecurrenceRule(BaseModel):
    frequency: Literal['DAILY', 'WEEKLY', 'MONTHLY']
    interval: int
    by_day: list[Literal['MO', 'TU', 'WE', 'TH', 'FR', 'SA', 'SU']] = []  # Applicable for WEEKLY
    by_month_day: list[int] = []  # Applicable for MONTHLY
    count: int = None  # Number of occurrences, if applicable
    until: str = None  # End date for the recurrence in YYYY-MM-DD format
