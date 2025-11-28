from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from typing import Optional, List
from src.utils.constants import Role

class FoodReviewCreate(BaseModel):
    dish_id: UUID
    rating: float = Field(ge=1, le=5)
    feedback: Optional[str] = None
    quantity: int = Field(ge=1)

class RestaurantReviewCreate(BaseModel):
    restaurant_id: UUID
    ambience: float = Field(ge=1, le=5)
    service: float = Field(ge=1, le=5)
    cleanliness: float = Field(ge=1, le=5)
    feedback: Optional[str] = None

class FoodReviewResponse(BaseModel):
    user_id: UUID
    name: str
    email: str
    dish_id: UUID
    dish_name: str
    feedback: Optional[str] = None
    rating: float

class UserType(BaseModel):
    name: str
    role: str
    phone_no: Optional[str]
    id: UUID
    email: EmailStr

class RestaurantReviewResponse(BaseModel):
      id: UUID
      user_id: UUID
      restaurant_id: UUID
      service: Optional[float]
      food: Optional[float]
      ambience: Optional[float]
      cleanliness: Optional[float]
      feedback: str
      user: UserType

class FoodReviewSummary(BaseModel):
    dish_name: Optional[str]
    rating: Optional[float]
    quantity: Optional[int]
    feedback: Optional[str]

class RestaurantReviewSummary(BaseModel):
    restaurant_name: Optional[str]
    service: Optional[float]
    food: Optional[float]
    ambience: Optional[float]
    cleanliness: Optional[float]
    feedback: Optional[str]

class UserReviewSummary(BaseModel):
    user_id: UUID
    name: str
    email: EmailStr
    food_reviews: List[FoodReviewSummary] = []
    restaurant_reviews: List[RestaurantReviewSummary] = []