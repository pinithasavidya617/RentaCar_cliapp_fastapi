from dataclasses import dataclass

from rent_a_car.models.booking_models import BookingResponse, BookingComplete, BookingCreate
from rent_a_car.repositories.booking_repository import BookingRepository, BookingException

@dataclass
class BookingService:
    booking_repo : BookingRepository

    def add_booking(self, booking:BookingCreate) -> BookingResponse:
        return self.booking_repo.add_booking(booking)

    def get_by_id(self, booking_id:int) -> BookingResponse:
        return self.booking_repo.booking_get_by_id(booking_id)

    def complete_booking(self, booking_id:int, mileage_after_end:float) -> BookingResponse:
        return self.booking_repo.complete_booking(booking_id, mileage_after_end)

    def delete_booking(self, booking_id:int)-> BookingResponse:
        return self.booking_repo.delete_booking(booking_id)