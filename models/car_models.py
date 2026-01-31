from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

class CarTypes(str, Enum): #Enum use for constant values, to more clean code, str used for equal value to the enum. Otherwise VAN == "van" is False
    SEDAN = "sedan"
    HATCHBACK = "hatchback"
    VAN = "van"
    LORRY = "lorry"

class FuelTypes(str, Enum):
    PETROL = "petrol"
    DIESEL = "diesel"
    ELECTRIC = "electric"

#print(CarTypes.VAN == "van")
# print(CarTypes.VAN.value)

class CarBase(BaseModel):
    make: str = Field(..., min_length=1, max_length=60, description="Car Manufacturer")
    model: str = Field(..., min_length=1, max_length=60, description="Car Model")
    year: int = Field(ge=2000, description="Manufacture year")
    car_type: CarTypes = Field(description="Type of car")
    fuel_type : FuelTypes = Field(description="Type of fuel")
    rate_per_km : float = Field(ge=0, le=1000, description="Rate per Kilometer")
    mileage : float = Field(ge=0, description= "Milage of the vehicle")
    licence_plate : str = Field(description="Licence Plate number")

class CarCreate(CarBase):#name class, good habit
    pass

class CarUpdate(CarBase):
    pass

class CarResponse(CarBase):
    id : int
    created_at : str
    updated_at :  str

class CarPatch(CarBase):
    make: Optional[str] = Field(None, min_length=1, max_length=60, description="Car Manufacturer")
    model: Optional[str] = Field(None, min_length=1, max_length=60, description="Car Model")
    year: Optional[int] = Field(None, ge=2000, description="Manufacture year")
    car_type: Optional[CarTypes] = Field(None, description="Type of car")
    fuel_type: Optional[FuelTypes] = Field(None, description="Type of fuel")
    rate_per_km: Optional[float] = Field(None, ge=0, le=1000, description="Rate per Kilometer")
    mileage: Optional[float] = Field(None, ge=0, description="Milage of the vehicle")
    licence_plate: Optional[str] = Field(None, description="Licence Plate number")