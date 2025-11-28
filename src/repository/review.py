from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from src.models.dishes import Dish
from src.models.food_reviews import FoodReview
from src.models.restaurant_reviews import RestaurantReview
from src.schema.dish import DishCreate, UpdatePrice
from src.utils.constants import Role, FoodCategory
from src.schema.review import FoodReviewCreate, RestaurantReviewCreate

class ReviewRepository:
    def __init__(self, db: Session):
        self.db = db

    def add_food_review(self, food_review: FoodReviewCreate, user_id: UUID):
        
        db_review = FoodReview(user_id = user_id,
                            dish_id = food_review.dish_id,
                            rating = food_review.rating,
                            feedback = food_review.feedback,
                            quantity = food_review.quantity,)
    
        self.db.add(db_review)
        self.db.commit()

    def get_food_review_by_user_id(self, user_id: UUID):
        db_dish = self.db.query(FoodReview).filter(FoodReview.user_id == user_id).all()
        return db_dish
    
    def get_restaurant_review_by_user_id(self, user_id: UUID):
        db_dish = self.db.query(RestaurantReview).filter(RestaurantReview.user_id == user_id).all()
        return db_dish
    
    def get_all_food_review(self):
        db_dish_review = self.db.query(FoodReview).all()
        return db_dish_review
    
    def get_food_review_by_dish_id(self, dish_id: UUID):
        db_dish_review = self.db.query(FoodReview).filter(FoodReview.dish_id == dish_id).all()
        return db_dish_review
    
    def get_food_review_by_restaurant_id(self, restaurant_id: UUID):
        db_dish_review = self.db.query(FoodReview).join(Dish, Dish.id == FoodReview.dish_id).filter(Dish.restaurant_id == restaurant_id).all()
        return db_dish_review
    
    def get_restaurant_review(self, restaurant_id: UUID):
        self.db.expire_all()
        db_dish = self.db.query(RestaurantReview).filter(RestaurantReview.restaurant_id == restaurant_id).all()
        return db_dish
    
    def add_restaurant_review(self, restaurant_review: RestaurantReviewCreate, 
                              food_rating: float, user_id: UUID):
        
        existing_review = (self.db.query(RestaurantReview).filter
         (RestaurantReview.restaurant_id == restaurant_review.restaurant_id)
            .filter(RestaurantReview.user_id == user_id)
            .first())

        if existing_review:
            existing_review.ambience = restaurant_review.ambience
            existing_review.cleanliness = restaurant_review.cleanliness
            existing_review.service = restaurant_review.service
            existing_review.feedback = restaurant_review.feedback
            existing_review.food = food_rating
            print(restaurant_review)
        else:
            new_review = RestaurantReview(user_id = user_id,
                                        restaurant_id = restaurant_review.restaurant_id,
                                        ambience = restaurant_review.ambience,
                                        service = restaurant_review.service,
                                        cleanliness = restaurant_review.cleanliness,
                                        food = food_rating,
                                        feedback = restaurant_review.feedback,)
    
            self.db.add(new_review)
        self.db.commit()
        return True

    def update_restaurant_food_rating(self, user_id: UUID, restaurant_id: UUID, average_food_rating: float):

        existing_review = (
            self.db.query(RestaurantReview)
            .filter(RestaurantReview.restaurant_id == restaurant_id)
            .filter(RestaurantReview.user_id == user_id)
            .first()
        )

        if existing_review:
            existing_review.food = average_food_rating
        else:
            new_review = RestaurantReview(
                user_id=user_id,
                restaurant_id=restaurant_id,
                food=average_food_rating
            )
            self.db.add(new_review)

        self.db.commit()
        return True


    def get_all_food_reviews(self):
        return self.db.query(FoodReview).all()
    
    def get_food_review_by_user_and_restaurant(self, user_id: UUID, restaurant_id: UUID):
        return (
        self.db.query(FoodReview).join(Dish, Dish.id == FoodReview.dish_id).filter
        (FoodReview.user_id == user_id).filter(Dish.restaurant_id == restaurant_id).all())

    def get_all_restaurant_reviews(self):
        return self.db.query(RestaurantReview).all()
