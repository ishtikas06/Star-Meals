from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from src.models.images import Image
from src.models.restaurants import Restaurant
from src.schema.restaurant import RestaurantCreate, RestaurantResponse, RestaurantUpdate
from src.utils.constants import Role

class ImageRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, image_url: str, restaurant_id: UUID):
        db_image = Image(url = image_url,
                        restaurant_id = restaurant_id,
                        )
    
        self.db.add(db_image)
        self.db.commit()
    
    def get_all(self, restaurant_id: UUID):
        db_image = self.db.query(Image).filter(Image.restaurant_id == restaurant_id).all()
        return db_image
    
    # def update(self, db_user: User):
    #     self.db.commit()
    #     self.db.refresh(db_user)
    #     return db_user  
    
    # def add_image(self, ):
    #     self.db.commit()

    def delete(self, id: UUID):
        db_image = self.db.query(Image).filter(Image.id == id).first()
        self.db.delete(db_image)
        self.db.commit()