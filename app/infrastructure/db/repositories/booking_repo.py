from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domain.bookings.entities import Booking
from app.domain.bookings.repositories import IBookingRepository

class BookingRepository(IBookingRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, booking: Booking) -> Booking:
        self.session.add(booking)
        await self.session.commit()
        await self.session.refresh(booking)
        return booking

    async def get(self, booking_id: int) -> Booking:
        result = await self.session.execute(select(Booking).where(Booking.id == booking_id))
        return result.scalars().first()

    async def list(self) -> list[Booking]:
        result = await self.session.execute(select(Booking))
        return result.scalars().all()

    async def delete(self, booking_id: int) -> None:
        booking = await self.get(booking_id)
        if booking:
            await self.session.delete(booking)
            await self.session.commit()