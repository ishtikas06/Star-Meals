from sqlalchemy.orm import Session
from fastapi import HTTPException
from uuid import UUID
from src.repository.review import ReviewRepository
from src.repository.dish import DishRepository
from src.repository.restaurant import RestaurantRepository
from src.schema.review import FoodReviewCreate, RestaurantReviewCreate, FoodReviewResponse
from src.utils.constants import ResponseMessage

class ReviewService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = ReviewRepository(self.db)
        self.dish_repo = DishRepository(self.db)
        self.restaurant_repo = RestaurantRepository(self.db)

    def add_food_review(self, food_review: FoodReviewCreate, user_id: UUID):
        try:
            all_dish = self.dish_repo.get_dish_by_id(food_review.dish_id)
            if not all_dish:
                raise HTTPException(status_code=404, detail="Dish not found")
            self.repo.add_food_review(food_review, user_id)
            food_review = self.repo.get_food_review_by_user_and_restaurant(user_id, all_dish.restaurant_id)
            if food_review:
                total_ratings = [r.rating for r in food_review if r.rating is not None]
                average_food_rating = sum(total_ratings) / len(total_ratings) if total_ratings else None
            else:
                average_food_rating = 0
            self.repo.update_restaurant_food_rating(user_id, all_dish.restaurant_id, average_food_rating)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def add_restaurant_review(self, restaurant_review: RestaurantReviewCreate, user_id: UUID):
        try:
            all_restaurant = self.restaurant_repo.get_restaurant_by_id(restaurant_review.restaurant_id)
            if not all_restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            food_review = self.repo.get_food_review_by_user_and_restaurant(user_id, restaurant_review.restaurant_id)
            if not food_review:
                average_food_rating = 0 
            else:
                total_ratings = [r.rating for r in food_review]
                average_food_rating = sum(total_ratings) / len(total_ratings)
            self.repo.add_restaurant_review(restaurant_review, average_food_rating, user_id)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def get_restaurant_review(self, restaurant_id: UUID):
        try:
            restaurant_review = self.repo.get_restaurant_review(restaurant_id)
        
            if not restaurant_review:
                average_restaurant_rating = None
                return [[], average_restaurant_rating]
            else:
                total_ambience = [r.ambience for r in restaurant_review if r.ambience is not None]
                total_service = [r.service for r in restaurant_review if r.service is not None]
                total_cleanliness = [r.cleanliness for r in restaurant_review if r.cleanliness is not None]
                total_food = [r.food for r in restaurant_review if r.food is not None]

                average_ambience_rating = sum(total_ambience) / len(total_ambience) if total_ambience else 0
                average_service_rating = sum(total_service) / len(total_service) if total_service else 0
                average_cleanliness_rating = sum(total_cleanliness) / len(total_cleanliness) if total_cleanliness else 0
                average_food_rating = sum(total_food) / len(total_food) if total_food else 0

                average_restaurant_rating = (average_ambience_rating + 
                                             average_cleanliness_rating +
                                             average_food_rating + 
                                             average_service_rating)/4
                
            formatted_reviews = []
            for r in restaurant_review:
                formatted_reviews.append({
                    "restaurant_id": r.restaurant_id,
                    "name": r.user.name if r.user else None,
                    "email": r.user.email if r.user else None,
                    "service": r.service,
                    "food": r.food,
                    "ambience": r.ambience,
                    "cleanliness": r.cleanliness,
                    "feedback": r.feedback,
                })
                
                return [formatted_reviews, average_restaurant_rating]
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def get_dish_review(self, restaurant_id: UUID):
        try:
            food_review = self.repo.get_food_review_by_restaurant_id(restaurant_id)
            list_review = []
            for review in food_review:
                current_review = FoodReviewResponse(user_id= review.user_id,
                                                      name= review.user.name,
                                                      email= review.user.email,
                                                      dish_id=review.dish_id,
                                                      dish_name= review.dish.name,
                                                      feedback=review.feedback,
                                                      rating=review.rating)
                list_review.append(current_review)
            return list_review
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def get_all_dish_review(self):
        try:
            food_review = self.repo.get_all_food_review()
            list_review = []
            for review in food_review:
                current_review = FoodReviewResponse(user_id= review.user_id,
                                                      user_name= review.user.name,
                                                      user_email= review.user.email,
                                                      dish_id=review.dish_id,
                                                      dish_name= review.dish.name,
                                                      feedback=review.feedback,
                                                      rating=review.rating)
                list_review.append(current_review)
            return list_review
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def get_all_review_by_user(self, user_id: UUID):
        try:
            food_review = self.repo.get_food_review_by_user_id(user_id)
            restaurant_review = self.repo.get_restaurant_review_by_user_id(user_id)

            user_data = {}
            for fr in food_review:
                user_id = str(fr.user_id)
                if user_id not in user_data:
                    user_data[user_id] = {"user_id": user_id,
                                        "name": fr.user.name,
                                        "email": fr.user.email,
                                        "food_reviews": [],
                                        "restaurant_reviews": []}

                user_data[user_id]["food_reviews"].append({
                    "dish_name": fr.dish.name if fr.dish else None,
                    "rating": fr.rating,
                    "quantity": fr.quantity,
                    "feedback": fr.feedback})

            for rr in restaurant_review:
                user_id = str(rr.user_id)
                if user_id not in user_data: 
                    user_data[user_id] = {"user_id": user_id,
                                        "name": rr.user.name,
                                        "email": rr.user.email,
                                        "food_reviews": [],
                                        "restaurant_reviews": []}

                user_data[user_id]["restaurant_reviews"].append({
                    "restaurant_name": rr.restaurant.name if rr.restaurant else None,
                    "service": rr.service,
                    "food": rr.food,
                    "ambience": rr.ambience,
                    "cleanliness": rr.cleanliness,
                    "feedback": rr.feedback})

            return list(user_data.values())
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")
        
    def get_all_reviews(self):
        try:
            food_reviews = self.repo.get_all_food_reviews()
            restaurant_reviews = self.repo.get_all_restaurant_reviews()

            user_data = {}

            for fr in food_reviews:
                user_id = str(fr.user_id)
                if user_id not in user_data:
                    user_data[user_id] = {"user_id": user_id,
                                        "name": fr.user.name,
                                        "email": fr.user.email,
                                        "food_reviews": [],
                                        "restaurant_reviews": []}

                user_data[user_id]["food_reviews"].append({
                    "dish_name": fr.dish.name if fr.dish else None,
                    "rating": fr.rating,
                    "quantity": fr.quantity,
                    "feedback": fr.feedback})

            for rr in restaurant_reviews:
                user_id = str(rr.user_id)
                if user_id not in user_data: 
                    user_data[user_id] = {"user_id": user_id,
                                        "name": rr.user.name,
                                        "email": rr.user.email,
                                        "food_reviews": [],
                                        "restaurant_reviews": []}

                user_data[user_id]["restaurant_reviews"].append({
                    "restaurant_name": rr.restaurant.name if rr.restaurant else None,
                    "service": rr.service,
                    "food": rr.food,
                    "ambience": rr.ambience,
                    "cleanliness": rr.cleanliness,
                    "feedback": rr.feedback})

            return list(user_data.values())
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")

        
        