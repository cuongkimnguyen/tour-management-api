from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domain.tours.entities import Tour
from app.domain.tours.repositories import ITourRepository

class TourRepository(ITourRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_tour(self, tour_id: int) -> Tour:
        result = await self.session.execute(select(Tour).where(Tour.id == tour_id))
        return result.scalars().first()

    async def create_tour(self, tour: Tour) -> Tour:
        self.session.add(tour)
        await self.session.commit()
        await self.session.refresh(tour)
        return tour

    async def list_tours(self) -> list[Tour]:
        result = await self.session.execute(select(Tour))
        return result.scalars().all()