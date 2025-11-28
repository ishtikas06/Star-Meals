from fastapi import Depends
from sqlalchemy.orm import Session
from src.db.database import get_db

from src.service.user import UserService
from src.service.restaurant import RestaurantService
from src.service.dish import DishService
from src.service.review import ReviewService

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

def get_restaurant_service(db: Session = Depends(get_db)) -> RestaurantService:
    return RestaurantService(db)

def get_dish_service(db: Session = Depends(get_db)) -> DishService:
    return DishService(db)

def get_review_service(db: Session = Depends(get_db)) -> ReviewService:
    return ReviewService(db)