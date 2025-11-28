from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy import asc, desc, func
from uuid import UUID
from typing import Optional
from src.models.restaurants import Restaurant
from src.schema.restaurant import RestaurantCreate, RestaurantUpdate
from src.utils.constants import Role
from src.models.dishes import Dish
from src.models.food_reviews import FoodReview
from src.models.restaurant_reviews import RestaurantReview
from src.models.revenue import RestaurantRevenue

class RestaurantRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, restaurant: RestaurantCreate, owner_id: UUID):
        db_restaurant = Restaurant(name = restaurant.name,
                        address = restaurant.address,
                        owner_id = owner_id
                        )
    
        self.db.add(db_restaurant)
        self.db.commit()
        self.db.refresh(db_restaurant)
        return db_restaurant
    
    def get_by_address(self, address: str):
        return self.db.query(Restaurant).filter(Restaurant.address == address).first()
    
    def get_all(self, skip: int, limit: int, sort_by: Optional[str],
            sort_order: Optional[str], name: Optional[str], rating: Optional[str]):
        
        revenue_subquery = (
        self.db.query(
            Dish.restaurant_id.label("restaurant_id"),
            func.sum(Dish.price * FoodReview.quantity).label("revenue")
        )
        .join(FoodReview, Dish.id == FoodReview.dish_id)
        .group_by(Dish.restaurant_id)
        .subquery()
    )

        rating_subquery = (
            self.db.query(
                RestaurantReview.restaurant_id.label("restaurant_id"),
                func.avg(
                    (
                        func.coalesce(RestaurantReview.food, 0) +
                        func.coalesce(RestaurantReview.service, 0) +
                        func.coalesce(RestaurantReview.ambience, 0) +
                        func.coalesce(RestaurantReview.cleanliness, 0)
                    ) / 4
                ).label("avg_rating")
            )
            .group_by(RestaurantReview.restaurant_id)
            .subquery()
        )

        query = (
            self.db.query(Restaurant, rating_subquery.c.avg_rating, revenue_subquery.c.revenue)
            .outerjoin(rating_subquery, rating_subquery.c.restaurant_id == Restaurant.id)
            .outerjoin(revenue_subquery, revenue_subquery.c.restaurant_id == Restaurant.id)
        )

        if name:
            query = query.filter(Restaurant.name.ilike(f"%{name}%"))

        if rating:
            if rating.lower() == "top":
                query = query.order_by(desc(rating_subquery.c.avg_rating))
            elif rating.lower() == "low":
                query = query.order_by(asc(rating_subquery.c.avg_rating))

        if sort_by:
            if sort_by == "rating":
                sort_column = rating_subquery.c.avg_rating
            elif sort_by == "revenue":
                sort_column = revenue_subquery.c.revenue
            else:
                sort_column = getattr(Restaurant, sort_by, None)

            if sort_column is not None:
                if sort_order and sort_order.lower() == "desc":
                    query = query.order_by(desc(sort_column))
                else:
                    query = query.order_by(asc(sort_column))

        query = query.offset(skip).limit(limit)
        return query.all()
    
    def get_by_owner_id(self, user_id: UUID):
        db_restaurant = self.db.query(Restaurant).filter(Restaurant.owner_id == user_id).all()
        return db_restaurant
    
    def get_restaurant_by_id(self, id: UUID):
        return self.db.query(Restaurant).filter(Restaurant.id == id).first()
    
    def get_top_and_bottom_restaurants(self):
        try:
            avg_ratings = (
                self.db.query(Restaurant.id, Restaurant.name,
                func.avg(FoodReview.rating).label("average_rating"),).join(Dish, Dish.restaurant_id == Restaurant.id)
                .join(FoodReview, FoodReview.dish_id == Dish.id)
                .group_by(Restaurant.id)
                .order_by(desc("average_rating"))
                .all()
            )

            if not avg_ratings:
                return {
                "top_5_restaurants": [],
                "bottom_5_restaurants": [],
            }

            top_5 = avg_ratings[:5]

            bottom_5 = avg_ratings[-5:]

            return {
                "top_5_restaurants": [{"id": r.id,
                                        "name": r.name,
                                        "average_rating": round(r.average_rating, 2) if r.average_rating else None}
                    for r in top_5],
                "bottom_5_restaurants": [{"id": r.id,
                                            "name": r.name,
                                            "average_rating": round(r.average_rating, 2) if r.average_rating else None}
                    for r in bottom_5],
            }

        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error fetching data: {str(e)}")

    def delete(self, id: UUID):
        db_restaurant = self.db.query(Restaurant).filter(Restaurant.id == id).first()
        self.db.delete(db_restaurant)
        self.db.commit()

    def update(self):
        self.db.commit()