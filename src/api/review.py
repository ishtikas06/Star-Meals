from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from typing import List
from src.schema.review import (FoodReviewCreate, RestaurantReviewCreate,
                               FoodReviewResponse, RestaurantReviewResponse, UserReviewSummary)
from src.utils.provider import get_review_service
from src.utils.constants import ResponseMessage, Role
from src.utils.utility_functions import verify_role
from src.auth.jwt_auth import get_current_user

router = APIRouter(
    prefix="/reviews",
    tags=["reviews"],
)

@router.post("/food", response_model=dict)
async def add_food_review(food_review: FoodReviewCreate,
                   user: dict = Depends(get_current_user),
                   service = Depends(get_review_service)):
    try:
        service.add_food_review(food_review, user["id"])
        return {"message": ResponseMessage.REVIEW_ADDED}
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.post("/restaurant", response_model=dict)
async def add_restaurant_review(restaurant_review: RestaurantReviewCreate,
                   user: dict = Depends(get_current_user),
                   service = Depends(get_review_service)):
    try:
        service.add_restaurant_review(restaurant_review, user["id"])
        return {"message": ResponseMessage.REVIEW_ADDED}
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/restaurant")
def get_restaurant_review(restaurant_id: UUID,
                           service = Depends(get_review_service),
                           user: dict = Depends(get_current_user)):
    try:
        restaurant_review = service.get_restaurant_review(restaurant_id)
        return {"Restaurant rating" : restaurant_review[1], "Restaurant reviews": restaurant_review[0]}
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/dish", response_model=List[FoodReviewResponse])
def get_dish_review_by_restaurant(restaurant_id: UUID,
                        service = Depends(get_review_service),
                        user: dict = Depends(get_current_user)):
    try:
        dish_review = service.get_dish_review(restaurant_id)
        return dish_review
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/all", response_model=List[FoodReviewResponse])
def get_all_dish_review(service = Depends(get_review_service),
                        user: dict = Depends(get_current_user)):
    try:
        dish_review = service.get_all_dish_review()
        return dish_review
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/user/all", response_model=List[UserReviewSummary])
def get_all_reviews(service = Depends(get_review_service),
                    user = Depends(verify_role([Role.ADMIN.value]))):
    try:
        reviews = service.get_all_reviews()
        return reviews
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/user", )
def get_all_reviw_by_user(service = Depends(get_review_service),
                        user: dict = Depends(get_current_user)):
    try:
        print(user["id"])
        review = service.get_all_review_by_user(user["id"])
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    

          