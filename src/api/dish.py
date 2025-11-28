from fastapi import APIRouter, Depends, HTTPException, UploadFile, Form
from uuid import UUID
from typing import List, Optional
from src.schema.dish import DishCreate, DishResponse, UpdatePrice
from src.utils.provider import get_dish_service
from src.utils.constants import Role, ResponseMessage, FoodCategory
from src.utils.utility_functions import verify_role
from src.auth.jwt_auth import get_current_user
import json

router = APIRouter(
    prefix="/dish",
    tags=["dishes"],
)

@router.post("/", response_model=dict)
async def add_dish(name: str = Form(...),
                    price: float = Form(),
                    category: FoodCategory = Form(),
                    is_veg: bool = Form(),
                    restaurant_id: UUID = Form(),
                   image: Optional[UploadFile] = Form(),
                   user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value])),
                   service = Depends(get_dish_service)):
    try:
        await service.add_dish(name, price, category, is_veg, restaurant_id, image, user["id"])
        return {"message": ResponseMessage.ADD_DISH}
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/", response_model=List[DishResponse])
def get_dish_by_restaurant(restaurant_id: UUID,
                           service = Depends(get_dish_service),
                           user: dict = Depends(get_current_user)):
    try:
        return service.get_by_restaurant(restaurant_id, user["id"])
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.patch("/", response_model=DishResponse)
def edit_price(price: Optional[UpdatePrice],
               service = Depends(get_dish_service),
               user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value]))):
    try:
        dish = service.change_price(price, user["id"])
        return dish
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.delete("/")
def delete_dish(id: UUID,
                service = Depends(get_dish_service),
                user: dict = Depends(verify_role([Role.ADMIN.value, Role.OWNER.value]))):
    
    try:
        service.delete_dish(id)
        message = ResponseMessage.DELETE_DISH
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
          