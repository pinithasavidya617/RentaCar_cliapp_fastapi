from dataclasses import dataclass

from rent_a_car.repositories.car_repository import CarRepository
from rent_a_car.models.car_models import CarResponse, CarCreate, CarUpdate, CarPatch
@dataclass
class CarService:
    car_repository : CarRepository

    def create_car(self, car:CarCreate) -> CarResponse:
        return self.car_repository.create_car(car)

    def get_by_id(self, car_id:int) -> CarResponse:
        return self.car_repository.get_by_id(car_id)

    def update_car(self, car_id:int, car:CarUpdate) -> CarResponse:
        return self.car_repository.update_car(car_id, car)

    def patch_car(self, car_id:int, car_patch:CarPatch) -> CarResponse:
        return self.car_repository.patch_car(car_id, car_patch)

    def delete_car(self, car_id:int) -> CarResponse:
        return  self.car_repository.delete_car(car_id)