from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.database import get_db
from src.service.auth import AuthService
from src.auth.jwt_auth import get_current_user, verify_token
from src.schema.user import UserLogin
from src.schema.response import ModelResponse, ErrorResponse

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.post("/login", response_model=dict)
def login(user: UserLogin, db: Session = Depends(get_db)):
    try:
        service = AuthService(db)
        token = service.login(user)
        user = verify_token(token)
        response = {"token": token, "role": user["role"]}
        return response
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

@router.get("/get_user", response_model=dict)
def get_user(current_user: str = Depends(get_current_user)):
    try:
        return current_user
    except HTTPException as e:
        raise e
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
