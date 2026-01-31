from fastapi import APIRouter, status, HTTPException
from rent_a_car.models.car_models import CarPatch, CarUpdate, CarResponse, CarCreate
from rent_a_car.repositories.car_repository import CarRepository, CarException
from rent_a_car.dependency import car_service

router = APIRouter(prefix="/cars" , tags=["cars"])

@router.post("/", response_model=CarResponse, status_code=status.HTTP_201_CREATED)
def create_car(car: CarCreate) -> CarResponse:
    try:
        return car_service.create_car(car)
    except CarException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))

@router.get("/id/{car_id}")
def get_by_id(car_id:int):
    try:
        return car_service.get_by_id(car_id)
    except CarException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.put("/{car_id}")
def update_car(car_id:int, car: CarUpdate):
    try:
        return car_service.update_car(car_id, car)
    except CarException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.patch("/{car_id}")
def patch_car(car_id: int, car_patch:CarPatch):
    try:
        return car_service.patch_car(car_id, car_patch)
    except CarException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.delete("/{car_id}")
def delete_car(car_id: int):
    try:
        return car_service.delete_car(car_id)
    except CarException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))