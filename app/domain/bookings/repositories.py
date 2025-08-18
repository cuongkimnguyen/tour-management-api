from abc import ABC, abstractmethod

class IBookingRepository(ABC):
    @abstractmethod
    def create_booking(self, booking_data):
        pass

    @abstractmethod
    def get_booking(self, booking_id: int):
        pass

    @abstractmethod
    def update_booking(self, booking_id: int, booking_data):
        pass

    @abstractmethod
    def delete_booking(self, booking_id: int):
        pass

    @abstractmethod
    def list_bookings(self, user_id: int):
        pass