from fastapi import APIRouter, Depends, HTTPException, UploadFile
from uuid import UUID
from src.schema.user import UserCreate, UserResponse, UserUpdate, ChangePassword
from src.auth.jwt_auth import get_current_user
from src.utils.provider import get_user_service
from src.utils.constants import ResponseMessage

router = APIRouter(
    prefix="/user",
    tags=["user"]
)

@router.post("/customer", response_model=UserResponse)
async def register_customer(user: UserCreate, 
                  service = Depends(get_user_service)):
    try:
        db_user = await service.register_customer(user)
        return db_user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

@router.patch("/{id}", response_model=UserResponse)
async def update_user(user_update: UserUpdate, 
                service = Depends(get_user_service),
                user = Depends(get_current_user)):
    try:
        db_user = service.update(user["id"], user_update)
        return db_user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

@router.patch("/password", response_model=UserResponse)
async def update_password(passwords: ChangePassword, 
                service = Depends(get_user_service),
                user = Depends(get_current_user)):
    try:
        db_user =  service.change_password(user["id"], passwords)
        return db_user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
@router.post("/image", response_model=dict)
async def upload_picture(image: UploadFile,
                         service = Depends(get_user_service),
                         user: dict = Depends(get_current_user)):
    try:
        await service.upload_file(user["id"], image)
        return {"message": ResponseMessage.IMAGE_UPLOAD}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

@router.delete("/{id}", response_model=dict)
def delete_user(id: UUID, 
                service = Depends(get_user_service)):
    try:
        service.delete(id)
        return {"message": ResponseMessage.DELETE_USER}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
