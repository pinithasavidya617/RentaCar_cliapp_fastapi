from rent_a_car.models.booking_models import BookingCreate, BookingResponse, BookingBase, BookingComplete
from datetime import datetime
from typing import Dict, Optional

from rent_a_car.repositories.car_repository import CarRepository
from rent_a_car.repositories.user_reposiitory import UserRepository


class BookingException(Exception):
    pass

class BookingRepository:
    def __init__(self, car_repo: CarRepository, user_repo : UserRepository):
        self.car_repo : CarRepository = car_repo
        self.user_repo : UserRepository = user_repo
        self.__bookings : Dict[int, BookingResponse] = {}
        self.__counter : int = 1


    def add_booking(self ,booking:BookingCreate) -> BookingResponse:
        # print("Cars in repo:", self.car_repo.list_cars())
        # print("Users in repo:", self.user_repo.list_users())

        car = self.car_repo.get_by_id(booking.car_id)
        user = self.user_repo.get_by_id(booking.user_id)

        if car is None:
            raise BookingException("Car not found!")

        if user is None:
            raise BookingException("User not found!")

        booking_obj = BookingResponse(
            id=self.__counter,
            user_id=booking.user_id,
            car_id=booking.car_id,
            total_price=0.0,
            status= "Ongoing",
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()
        )

        self.__bookings[self.__counter] = booking_obj
        self.__counter += 1
        return booking_obj

    def booking_get_by_id(self, booking_id : int) -> BookingResponse:
        if booking_id is None:
            raise BookingException("Booking id seems empty!")

        return self.__bookings.get(booking_id)

    def complete_booking(self, booking_id:int, mileage_after_end:float) -> BookingResponse:
        existing_booking = self.__bookings[booking_id]
        if existing_booking is None:
            raise BookingException("Booking not found!")

        car = self.car_repo.get_by_id(existing_booking.car_id)
        if not car:
            raise BookingException("Car not found or unavailable!")

        distance = mileage_after_end - car.mileage
        if distance < 0:
            raise BookingException("Invalid mileage")

        base_price = 1000
        total_price = base_price + (car.rate_per_km * distance)

        booking_complete = BookingResponse(
            id=booking_id,
            user_id=existing_booking.user_id,
            car_id=existing_booking.car_id,
            total_price=total_price,
            status="Completed",
            created_at=existing_booking.created_at,
            updated_at=datetime.now().isoformat()
        )
        self.__bookings[booking_id] = booking_complete
        car.mileage += distance
        return booking_complete

    def delete_booking(self, booking_id:int)-> BookingResponse:
        if self.booking_get_by_id(booking_id) is None:
            raise BookingException("Booking not found!")

        return self.__bookings.pop(booking_id)