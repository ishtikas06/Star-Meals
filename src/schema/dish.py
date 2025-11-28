from pydantic import BaseModel, field_validator, Field
from typing import Optional
from uuid import UUID
from src.utils.constants import FoodCategory
from src.utils.validators import check_valid_name

class DishCreate(BaseModel):
    name: str
    price: float = Field(ge=1)
    category: FoodCategory
    is_veg: bool
    restaurant_id: UUID

    _name = field_validator("name")(check_valid_name)

class DishResponse(DishCreate):
    id: UUID
    image: Optional[str] = None
    rating: Optional[float] = None

class UpdatePrice(BaseModel):
    price: Optional[float] = Field(ge=1)