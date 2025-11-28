from sqlalchemy.orm import Session
from fastapi import HTTPException, UploadFile
from uuid import UUID
from src.repository.restaurant import RestaurantRepository
from src.repository.image import ImageRepository
from src.repository.dish import DishRepository
from src.repository.review import ReviewRepository
from src.repository.revenue import RevenueRepository
from src.schema.restaurant import RestaurantCreate, RestaurantResponseAdmin, RestaurantUpdate
from src.repository.restaurant_summary import RestaurantSummaryRepository
from src.service.review import ReviewService
from src.utils.utility_functions import upload_image
from src.utils.constants import ResponseMessage
from src.service.customer_summary import generate_insight
from src.service.owner_summary import generate_summary
import json

class RestaurantService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = RestaurantRepository(self.db)
        self.image_repo = ImageRepository(self.db)
        self.dish_repo = DishRepository(self.db)
        self.review_repo = ReviewRepository(self.db)
        self.revenue_repo = RevenueRepository(self.db)
        self.rest_summary_repo = RestaurantSummaryRepository(self.db)

    async def add_restaurant(self, restaurant: RestaurantCreate, owner_id: UUID):
        try:
            current = self.repo.get_by_address(restaurant.address)
            if current:
                raise HTTPException(status_code=409, detail="Already restaurant present at this location.")
            db_restaurant = self.repo.add(restaurant, owner_id)
            return db_restaurant
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def get_by_id(self, restaurant_id: UUID, role: str):
        try:
            db_restaurant = self.repo.get_restaurant_by_id(restaurant_id)
            if not db_restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            revenue = self.get_revenue(restaurant_id)
            review_service = ReviewService(self.db)
            rating = review_service.get_restaurant_review(restaurant_id)
            if str(role) != "admin":
                restaurant_detail = RestaurantResponseAdmin(id= db_restaurant.id,
                                                    name= db_restaurant.name,
                                                    address= db_restaurant.address,
                                                    owner= db_restaurant.owner.name,
                                                    rating= rating[1] if rating else None)
            else:
                restaurant_detail = RestaurantResponseAdmin(id= db_restaurant.id,
                                                    name= db_restaurant.name,
                                                    address= db_restaurant.address,
                                                    owner= db_restaurant.owner.name,
                                                    rating= rating[1] if rating else None,
                                                    revenue=revenue)
            return restaurant_detail
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
    def get_all_restaurants(self, role: str,skip: int, limit: int , 
                            sort_by: str, sort_order: str, name: str, rating: str):
        try:
            db_restaurant = self.repo.get_all(skip,limit,sort_by,sort_order,name, rating)
            if str(role) != "admin":
                list_restaurant = []
                for restaurants in db_restaurant:
                        restaurant = restaurants[0]
                        revenue = self.get_revenue(restaurant.id)
                        review_service = ReviewService(self.db)
                        rating = review_service.get_restaurant_review(restaurant.id)
                        restaurant_detail = RestaurantResponseAdmin(id= restaurant.id,
                                                            name= restaurant.name,
                                                            address= restaurant.address,
                                                            owner= restaurant.owner.name,
                                                            rating= rating[1] if rating else None,
                                                            image = [img.url for img in restaurant.images])
                        list_restaurant.append(restaurant_detail)
            else:
                list_restaurant = []
                for restaurants in db_restaurant:
                        restaurant = restaurants[0]
                        revenue = self.get_revenue(restaurant.id)
                        review_service = ReviewService(self.db)
                        rating = review_service.get_restaurant_review(restaurant.id)
                        restaurant_detail = RestaurantResponseAdmin(id= restaurant.id,
                                                            name= restaurant.name,
                                                            address= restaurant.address,
                                                            owner= restaurant.owner.name,
                                                            rating= rating[1] if rating else None,
                                                            revenue=revenue,
                                                            image = [img.url for img in restaurant.images])
                        list_restaurant.append(restaurant_detail)
            return list_restaurant
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def get_my_restaurants(self, user_id: str):
        try:
            db_restaurant = self.repo.get_by_owner_id(user_id)
            list_restaurant = []
            for restaurant in db_restaurant:
                    revenue = self.get_revenue(restaurant.id)
                    review_service = ReviewService(self.db)
                    rating = review_service.get_restaurant_review(restaurant.id)
                    restaurant_detail = RestaurantResponseAdmin(id= restaurant.id,
                                                        name= restaurant.name,
                                                        address= restaurant.address,
                                                        owner= restaurant.owner.name,
                                                        rating= rating[1] if rating else None,
                                                        revenue=revenue,
                                                        image = [img.url for img in restaurant.images])
                    list_restaurant.append(restaurant_detail)
            return list_restaurant
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def get_owners_restaurants(self, owner_id: str):
        try:
            db_restaurant = self.repo.get_by_owner_id(owner_id)
            list_restaurant = []
            for restaurant in db_restaurant:
                    revenue = self.get_revenue(restaurant.id)
                    review_service = ReviewService(self.db)
                    rating = review_service.get_restaurant_review(restaurant.id)
                    restaurant_detail = RestaurantResponseAdmin(id= restaurant.id,
                                                        name= restaurant.name,
                                                        address= restaurant.address,
                                                        owner= restaurant.owner.name,
                                                        rating= rating[1] if rating else None,
                                                        revenue=revenue,
                                                        image = [img.url for img in restaurant.images])
                    list_restaurant.append(restaurant_detail)
            return list_restaurant
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    async def get_summarized_feedback(self, restaurant_id: UUID, user_id: UUID):
        try:
            db_review = self.review_repo.get_restaurant_review(restaurant_id)
            if not db_review:
                context = "No review given"
            context = db_review
            restaurant = self.repo.get_restaurant_by_id(restaurant_id)
            if str(restaurant.owner_id) != str(user_id):
                llm_response = await generate_insight(context, restaurant_id)
            else:
                llm_response = await generate_summary(context)
            return llm_response
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")   
        
    async def get_summary_owner(self, restaurant_id: UUID, user_id: UUID):
        try:
            db_review = self.review_repo.get_restaurant_review(restaurant_id)
            if not db_review:
                context = "No review given"
            context = db_review
            restaurant = self.repo.get_restaurant_by_id(restaurant_id)
            if str(restaurant.owner_id) != str(user_id):
                response = await generate_insight(context, restaurant_id)
            else:
                db_response = self.rest_summary_repo.get_by_restaurant_id(restaurant_id)
                response = json.loads(db_response.summary_text)
            return response
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}") 

    def get_revenue(self, restaurant_id: UUID):
        try:
            db_dish = self.dish_repo.get_by_restaurant(restaurant_id)
            total_revenue = 0
            if not db_dish:
                return total_revenue
            else:
                for dish in db_dish:
                    food_reviews = self.review_repo.get_food_review_by_dish_id(dish.id)
                    if not food_reviews:
                        return total_revenue
                    for review in food_reviews:
                        revenue = (dish.price * review.quantity)
                        total_revenue += revenue if revenue else 0
            self.revenue_repo.add(restaurant_id, total_revenue)
            return total_revenue
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    async def upload_file(self, image: UploadFile, restaurant_id: UUID, user_id: UUID):
        try:
            db_restaurant = self.repo.get_restaurant_by_id(restaurant_id)
            if not db_restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            if str(db_restaurant.owner_id) != str(user_id):
                raise HTTPException(status_code=401, detail=ResponseMessage.UNAUTHORISED)
            image_url = await upload_image(image)
            self.image_repo.add(image_url, db_restaurant.id)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

    def delete(self, id: UUID, owner_id: UUID):
        try:
            db_restaurant = self.repo.get_restaurant_by_id(id)
            if not db_restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            if db_restaurant.owner_id != owner_id:
                raise HTTPException(status_code=401, detail=ResponseMessage.UNAUTHORISED)
            self.repo.delete(id)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def get_top_and_bottom_restaurants(self):
        return self.repo.get_top_and_bottom_restaurants()
    
    def edit_resraurant(self, restaurant_id: UUID, 
                        restaurant_update: RestaurantUpdate,
                        user_id: UUID):
        try:
            restaurant = self.repo.get_restaurant_by_id(restaurant_id)
            if not restaurant:
                raise HTTPException(status_code=404, detail="Restaurant not found")
            if str(restaurant.owner_id) != str(user_id):
                raise HTTPException(status_code=401, detail=f"You are not authorised for this task")
            if restaurant_update.name:
                restaurant.name = restaurant_update.name
            if restaurant_update.address:
                restaurant.address = restaurant_update.address
            self.repo.update()
            return restaurant
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
