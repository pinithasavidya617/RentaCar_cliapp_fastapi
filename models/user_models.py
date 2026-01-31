from typing import Optional
from pydantic import BaseModel, Field



class UserBase(BaseModel):
    name : str = Field(..., min_length=3, max_length=60, description="Username")
    nic : str = Field(..., description="NIC number")
    email : str = Field(..., pattern= r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', description="email address")
    address : str = Field(description="address")
    phone_number : str = Field(description="phone number")

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    pass

class UserResponse(UserCreate):
    id : int
    created_at : str
    updated_at : str


class UserPatch(UserBase):
    name: Optional[str] = Field(None, min_length=3, max_length=60, description="Username")
    nic: Optional[str] = Field(None, description="NIC number")
    email: Optional[str] = Field(None, pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', description="email address")
    address: Optional[str] = Field(None, description="address")
    phone_number: Optional[str] = Field(None, description="phone number")




