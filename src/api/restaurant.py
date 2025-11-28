from fastapi import APIRouter, Depends, HTTPException, UploadFile, Query
from uuid import UUID
from typing import List, Union, Optional
from src.schema.restaurant import RestaurantCreate, RestaurantResponse, RestaurantResponseAdmin, RestaurantUpdate
from src.utils.provider import get_restaurant_service
from src.utils.constants import Role, ResponseMessage, SortOrder
from src.utils.utility_functions import verify_role
from src.auth.jwt_auth import get_current_user

router = APIRouter(
    prefix="/restaurant",
    tags=["restaurant"],
)

@router.get("/overview", response_model=dict)
async def get_top_and_bottom_restaurants(service= Depends(get_restaurant_service),
                                   user = Depends(get_current_user)):
    try:
        return service.get_top_and_bottom_restaurants()
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.post("/", response_model=RestaurantResponse)
async def add_restaurant(restaurant: RestaurantCreate, 
                         user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value])),
                         service = Depends(get_restaurant_service)):
    try:
        db_restaurant = await service.add_restaurant(restaurant, user["id"])
        return db_restaurant
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
    
@router.get("/", response_model=Union[List[RestaurantResponse], List[RestaurantResponseAdmin]])
def view_all_restaurants(skip: Optional[int] = Query(0, ge=0),
                        limit: Optional[int] = Query(10, gt=0, le=30),
                        sort_by: Optional[str] = Query(None),
                        sort_order: Optional[str] = Query(SortOrder.asc),
                        name: Optional[str] = Query(None),
                        rating_filter: Optional[str] = Query(None),
                        service = Depends(get_restaurant_service),
                        user = Depends(get_current_user)):
    try:
        return service.get_all_restaurants(user["role"],skip,limit,sort_by,sort_order,name,rating_filter)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/my", response_model=List[RestaurantResponseAdmin])
async def view_my_restaurants(user = Depends(get_current_user),
                        service = Depends(get_restaurant_service)):
    try:
        return service.get_my_restaurants(user["id"])
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/revenue", response_model=dict)
async def get_restaurant_revenue(restaurant_id: UUID,
                                 service = Depends(get_restaurant_service),
                                 user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value]))):
    try:
        revenue = service.get_revenue(restaurant_id)
        return {"Restaurant revenue": revenue}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/edit", response_model=RestaurantResponse)
async def edit_restaurant_detail(restaurant_id: UUID,
                                 restaurant_update: RestaurantUpdate,
                                 service = Depends(get_restaurant_service),
                                 user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value]))):
    try:
        return service.edit_restaurant(restaurant_id, restaurant_update, user["id"])
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/restaurant/feedback", response_model=dict)
async def get_restaurant_feedback(restaurant_id: UUID,
                                 service = Depends(get_restaurant_service),
                                 user: dict = Depends(get_current_user)):
    try:
        review = await service.get_customer_feedback(restaurant_id, user["id"])
        return {"Restaurant_review": review}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/restaurant/feedback/owner", response_model=dict)
async def get_restaurant_feedback_owner(restaurant_id: UUID,
                                 service = Depends(get_restaurant_service),
                                 user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value]))):
    try:
        review = await service.get_summary_owner(restaurant_id, user["id"])
        return {"Restaurant_review": review}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/owner", response_model=List[RestaurantResponseAdmin])
async def view_owners_restaurants(owner_id: UUID,
                                user: dict = Depends(verify_role([Role.ADMIN.value])),
                                service = Depends(get_restaurant_service)):
    try:
        return service.get_owners_restaurants(owner_id)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/{restaurant_id}", response_model=RestaurantResponseAdmin)
def get_restaurant_by_id(restaurant_id: UUID,
                         service = Depends(get_restaurant_service),
                         user = Depends(get_current_user)):
    try:
        return service.get_by_id(restaurant_id, user["role"])
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.post("/image", response_model=dict)
async def upload_picture(image: UploadFile,
                         restaurant_id: UUID,
                         service = Depends(get_restaurant_service),
                         user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value]))):
    try:
        await service.upload_file(image, restaurant_id, user["id"])
        return {"message": ResponseMessage.IMAGE_UPLOAD}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
    

@router.delete("/{id}", response_model=dict)
async def delete_restaurant(id: UUID,
                    user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value])),
                    service = Depends(get_restaurant_service)):
    try:
        await service.delete(id, user["id"])
        return {"message": ResponseMessage.DELETE_USER}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
