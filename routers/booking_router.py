from fastapi import APIRouter, status, HTTPException
from rent_a_car.models.booking_models import BookingResponse, BookingComplete, BookingCreate
from rent_a_car.repositories.booking_repository import BookingRepository, BookingException
from rent_a_car.dependency import booking_service

router = APIRouter(prefix="/bookings", tags=["bookings"])

@router.post("/", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def add_booking(booking:BookingCreate)-> BookingResponse:
    try:
        return booking_service.add_booking(booking)
    except BookingException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))

@router.get("/{booking_id}")
def get_by_id(booking_id:int) -> BookingResponse:
    try:
        return booking_service.get_by_id(booking_id)
    except BookingException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.patch("/{booking_id}/complete")
def complete_booking(booking_id:int, booking:BookingComplete)-> BookingResponse:
    try:
        return booking_service.complete_booking(booking_id, booking.mileage_after_end)
    except BookingException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.delete("/{booking_id}")
def delete_booking(booking_id:int)-> BookingResponse:
    try:
        return booking_service.delete_booking(booking_id)
    except BookingException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))