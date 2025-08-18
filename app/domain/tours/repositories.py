from abc import ABC, abstractmethod
from typing import List
from app.domain.tours.entities import Tour

class ITourRepository(ABC):
    @abstractmethod
    def get_tour(self, tour_id: int) -> Tour:
        pass

    @abstractmethod
    def list_tours(self, offset: int = 0, limit: int = 100) -> List[Tour]:
        pass

    @abstractmethod
    def create_tour(self, tour: Tour) -> Tour:
        pass

    @abstractmethod
    def update_tour(self, tour: Tour) -> Tour:
        pass

    @abstractmethod
    def delete_tour(self, tour_id: int) -> None:
        pass