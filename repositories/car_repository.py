from datetime import datetime
from typing import Dict
from rent_a_car.models.car_models import CarResponse, CarCreate, CarUpdate, CarPatch


class CarException(Exception):
    pass


class CarRepository:
    def __init__(self):
        self.__data : Dict[int, CarResponse] = {}
        self.__count: int = 1

    def create_car(self, car : CarCreate) -> CarResponse:
        car_obj = CarResponse(
            id=self.__count,
            make=car.make,
            model=car.model,
            year=car.year,
            car_type= car.car_type,
            fuel_type=car.fuel_type,
            rate_per_km=car.rate_per_km,
            mileage=car.mileage,
            licence_plate=car.licence_plate,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()

        )

        self.__data[self.__count] = car_obj
        self.__count += 1
        return car_obj

    def get_by_id(self, car_id:int) -> CarResponse:
        if car_id is None:
            raise CarException("Car id seems empty!")
        return self.__data.get(car_id)

    def update_car(self, car_id : int,  car : CarUpdate) -> CarResponse:
        if self.get_by_id(car_id) is None:
            raise CarException("Car ID not found!")

        existing_car = self.__data[car_id]
        updated_car = CarResponse(
            id=car_id,
            make=car.make,
            model=car.model,
            year=car.year,
            car_type=car.car_type,
            fuel_type=car.fuel_type,
            rate_per_km=car.rate_per_km,
            mileage=car.mileage,
            licence_plate=car.licence_plate,
            created_at=existing_car.created_at,
            updated_at=datetime.now().isoformat()

        )

        self.__data[car_id] = updated_car
        return updated_car

    def patch_car(self, car_id:int, car_patch:CarPatch) -> CarResponse:
        if self.get_by_id(car_id) is None:
            raise CarException("Car ID not found!")

        existing_car = self.__data[car_id]
        updated_data = car_patch.model_dump(exclude_unset=True)
        updated_car = existing_car.model_copy(update=updated_data)
        self.__data[car_id] = updated_car
        return updated_car

    def delete_car(self, car_id:int) -> CarResponse:
        if self.get_by_id(car_id) is None:
            raise CarException("Car ID not found!")
        return self.__data.pop(car_id)

    # def list_cars(self):
    #     return list(self.__data.values())


if __name__ == '__main__':
    car_repo = CarRepository()
    print(car_repo.get_by_id(19))