import cloudinary
from cloudinary.uploader import upload
from typing import List
from fastapi import HTTPException, Depends, status, UploadFile
from passlib.context import CryptContext
from src.auth.jwt_auth import get_current_user
from src.core.config import settings
from src.utils.constants import ResponseMessage
from src.schema.response import ErrorResponse, ModelResponse

pwd_context = CryptContext(schemes=["argon2"])

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_hash_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

def verify_role(allowed_roles: list):
    def role_dependency(payload: dict = Depends(get_current_user)):
        user_role = payload.get("role")
        if user_role not in allowed_roles:
            return ModelResponse(error=
                ErrorResponse(status_code=401,
                detail=ResponseMessage.UNAUTHORISED)
            )
        return payload 
    return role_dependency

cloudinary.config(
    cloud_name=settings.CLOUDINARY_CLOUD_NAME,
    api_key=settings.CLOUDINARY_API_KEY,
    api_secret=settings.CLOUDINARY_API_SECRET
)

async def upload_image(image: UploadFile):
    try:
        upload_result = upload(image.file)
        file_url = upload_result['secure_url']
        return file_url
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
                            detail=f"Error uploading images: {e}")
    
def format_chat_response(reply: str):
    return reply.strip()


