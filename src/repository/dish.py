from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from src.models.dishes import Dish
from src.schema.dish import DishCreate, UpdatePrice
from src.utils.constants import Role, FoodCategory

class DishRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, name: str,
                        price: float,
                        category: FoodCategory, 
                        is_veg: bool, 
                        restaurant_id: UUID, 
                        image_url: str):
        
        db_dish = Dish(name = name,
                            price = price,
                            category = category,
                            is_veg = is_veg,
                            image = image_url,
                            restaurant_id = restaurant_id)
    
        self.db.add(db_dish)
        self.db.commit()

    def get_dish_by_id(self, id: UUID):
        db_dish = self.db.query(Dish).filter(Dish.id == id).first()
        return db_dish

    def update_price(self, db_dish: Dish):
        self.db.commit()
        self.db.refresh(db_dish)
        return db_dish
    
    def get_dish_by_name(self, name: str, restaurant_id: UUID):
        db_dish = self.db.query(Dish).filter(Dish.name == name, Dish.restaurant_id == restaurant_id).first()
        return db_dish
    
    def get_by_restaurant(self, restaurant_id: UUID):
        db_dish = self.db.query(Dish).filter(Dish.restaurant_id == restaurant_id).all()
        return db_dish

    def delete(self, id: UUID):
        db_dish = self.db.query(Dish).filter(Dish.id == id).first()
        self.db.delete(db_dish)
        self.db.commit(); 