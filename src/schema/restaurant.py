from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, List
from uuid import UUID
from src.utils.validators import check_restaurant_name, check_address

class RestaurantCreate(BaseModel):
    name: str
    address: str

    _name = field_validator("name")(check_restaurant_name)
    _address = field_validator("address")(check_address)

class RestaurantResponse(RestaurantCreate):
    id: UUID
    owner_id: UUID

class RestaurantResponseAdmin(RestaurantCreate):
    id: UUID
    owner: str
    rating: Optional[float] = None
    revenue: Optional[float] = None
    image: Optional[List[str]] = None

class RestaurantUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None

    _name = field_validator("name")(check_restaurant_name)
    _address = field_validator("address")(check_address)