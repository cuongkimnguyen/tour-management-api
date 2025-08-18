from app.domain.tours.entities import Tour
from app.domain.tours.repositories import ITourRepository

class CreateTour:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def execute(self, title: str, destination: str, duration_days: int, description: str):
        tour = Tour(title=title, destination=destination, duration_days=duration_days, description=description)
        self.tour_repository.add(tour)
        return tour

class ListTours:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def execute(self):
        return self.tour_repository.list_all()

class GetTour:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def execute(self, tour_id: int):
        return self.tour_repository.get(tour_id)

class UpdateTour:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def execute(self, tour_id: int, title: str, destination: str, duration_days: int, description: str):
        tour = self.tour_repository.get(tour_id)
        if tour:
            tour.title = title
            tour.destination = destination
            tour.duration_days = duration_days
            tour.description = description
            self.tour_repository.update(tour)
            return tour
        return None

class DeleteTour:
    def __init__(self, tour_repository: ITourRepository):
        self.tour_repository = tour_repository

    def execute(self, tour_id: int):
        return self.tour_repository.delete(tour_id)