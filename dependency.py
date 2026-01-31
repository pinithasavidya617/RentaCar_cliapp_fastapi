# repositories.py
from rent_a_car.repositories.car_repository import CarRepository
from rent_a_car.repositories.user_reposiitory import UserRepository
from rent_a_car.repositories.booking_repository import BookingRepository
from rent_a_car.services.car_service import CarService
from rent_a_car.services.booking_service import BookingService
from rent_a_car.services.user_service import UserService

# Single shared in-memory repositories
car_repo = CarRepository()
user_repo = UserRepository()
booking_repo = BookingRepository(car_repo=car_repo, user_repo=user_repo)

# Services using the shared repos
car_service = CarService(car_repository=car_repo)
booking_service = BookingService(booking_repo=booking_repo)
user_service = UserService(user_repository=user_repo)