from datetime import datetime

from pydantic import Field, BaseModel
from typing import Optional

class BookingBase(BaseModel):
    car_id: int = Field(..., description="Car id for booking")
    user_id : int

class BookingResponse(BookingBase):
    id : int
    total_price : float
    status: str
    created_at : str
    updated_at : str

class BookingCreate(BookingBase):
    pass

class BookingComplete(BookingBase):
    mileage_after_end : float
