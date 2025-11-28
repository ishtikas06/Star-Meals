from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from typing import List
from src.schema.user import UserCreate, UserResponse, OwnerResponse
from src.utils.provider import get_user_service
from src.utils.constants import Role, ResponseMessage
from src.utils.utility_functions import verify_role

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(verify_role([Role.ADMIN.value]))]
)

@router.post("/owner", response_model=UserResponse)
async def register_owner(user: UserCreate, 
                  service = Depends(get_user_service)):
    try:
        db_user = await service.register_owner(user)
        return db_user
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.delete("/owner", response_model=dict)
async def delete_owner(id: UUID,
                 service = Depends(get_user_service)):
    try:
        await service.delete(id)
        return {"message": ResponseMessage.DELETE_USER}
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/view/owners", response_model=dict)
async def view_all_owners(service = Depends(get_user_service)):
    try:
        return service.get_all_owners()
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.get("/owners/{user_id}", response_model=OwnerResponse)
async def view_owners_by_id(user_id: UUID, service = Depends(get_user_service)):
    try:
        return service.get_owner_by_id(user_id)
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
