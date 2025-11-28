from sqlalchemy.orm import Session
from fastapi import HTTPException, UploadFile
from uuid import UUID
from src.repository.dish import DishRepository
from src.repository.image import ImageRepository
from src.repository.restaurant import RestaurantRepository
from src.repository.review import ReviewRepository
from src.schema.dish import UpdatePrice, DishResponse
from src.utils.utility_functions import upload_image
from src.utils.constants import ResponseMessage, FoodCategory

class DishService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = DishRepository(self.db)
        self.image_repo = ImageRepository(self.db)
        self.restaurant_repo = RestaurantRepository(self.db)
        self.review_repo = ReviewRepository(self.db)

    async def add_dish(self, name: str,
                        price: float,
                        category: FoodCategory, 
                        is_veg: bool, 
                        restaurant_id: UUID, 
                        image: UploadFile, 
                        user_id: UUID):
        try:
            db_dish = self.repo.get_dish_by_name(name, restaurant_id)
            if db_dish:
                raise HTTPException(status_code=409, detail="Dish already exists")
            db_restaurant = self.restaurant_repo.get_restaurant_by_id(restaurant_id)
            if not db_restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            if str(db_restaurant.owner_id) != str(user_id):
                raise HTTPException(status_code=401, detail=ResponseMessage.UNAUTHORISED)
            image_url = await upload_image(image)
            self.repo.add(name, price, category, is_veg, restaurant_id, image_url)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def get_by_restaurant(self, restaurant_id: UUID, user_id: UUID):
        try:
            db_dish = self.repo.get_by_restaurant(restaurant_id)
            list_dish = []
            for dish in db_dish:
                food_review = self.review_repo.get_food_review_by_dish_id(dish.id)
                if not food_review:
                    average_food_rating = None 
                else:
                    total_ratings = [r.rating for r in food_review]
                    average_food_rating = sum(total_ratings) / len(total_ratings)
                dish_detail = DishResponse(id=dish.id,
                                           name=dish.name,
                                           price=dish.price,
                                           category=dish.category,
                                           is_veg=dish.is_veg,
                                           restaurant_id=dish.restaurant_id,
                                           rating=average_food_rating,
                                           image = dish.image)
                list_dish.append(dish_detail)
            return list_dish
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
    
    def change_price(self, update_price: UpdatePrice, user_id: UUID):
        try:
            db_dish = self.repo.get_dish_by_id(update_price.id)
            if not db_dish:
                raise HTTPException(status_code=404, detail="Dish not found")
            db_restaurant = self.restaurant_repo.get_restaurant_by_id(db_dish.restaurant_id)
            if not db_restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            if str(db_restaurant.owner_id) != str(user_id):
                raise HTTPException(status_code=401, detail=ResponseMessage.UNAUTHORISED)
            if db_dish.price == update_price.price:
                raise HTTPException(status_code=409, detail="Price is same")
            db_dish.price = update_price.price
            updated_dish = self.repo.update_price(db_dish)
            food_review = self.review_repo.get_food_review_by_dish_id(updated_dish.id)
            if not food_review:
                    average_food_rating = None 
            else:
                    total_ratings = [r.rating for r in food_review]
                    average_food_rating = sum(total_ratings) / len(total_ratings)
            dish_detail = DishResponse(id=updated_dish.id,
                                           name=updated_dish.name,
                                           price=updated_dish.price,
                                           category=updated_dish.category,
                                           is_veg=updated_dish.is_veg,
                                           restaurant_id=updated_dish.restaurant_id,
                                           rating=average_food_rating)
            return dish_detail
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def delete_dish(self, id: UUID):
        try:
            dish = self.repo.get_dish_by_id(id)
            if not dish:
                raise HTTPException(status_code=404, detail="Dish not found")
            self.repo.delete(id)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")