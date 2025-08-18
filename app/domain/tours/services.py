from app.domain.tours.entities import Tour, Departure
from app.domain.tours.repositories import ITourRepository

class PricingService:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def calculate_price(self, tour_id: int, pax_adult: int, pax_child: int) -> float:
        tour = self.tour_repository.get_tour(tour_id)
        if not tour:
            raise ValueError("Tour not found")
        
        base_price = tour.price_base
        total_price = (base_price * pax_adult) + (base_price * 0.5 * pax_child)
        return total_price

class AvailabilityService:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def check_availability(self, tour_id: int, date: str, pax: int) -> bool:
        departures = self.tour_repository.get_departures(tour_id, date)
        available_seats = sum(dep.capacity - dep.seats_reserved for dep in departures)
        return available_seats >= pax

class TourService:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def create_tour(self, tour: Tour) -> Tour:
        return self.tour_repository.add_tour(tour)

    def get_tour_details(self, tour_id: int) -> Tour:
        return self.tour_repository.get_tour(tour_id)