import jwt
from uuid import uuid4
from datetime import datetime, timezone, timedelta
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from src.core.config import settings
from src.models.users import User

security = HTTPBearer()

def create_access_token(user: User):
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTE)
    jti = str(uuid4())

    try:
        payload: dict = {
                "name": user.name,
                "id" : str(user.id),
                "role": (user.role.value),
                "email": user.email,
                "iat": now,
                "exp": expire,
                "jti": jti,
                "iss": settings.ISSUER,
                "aud": settings.AUDIENCE,
            }

        token = jwt.encode(payload, settings.SECRET_KEY, settings.ALGORITHM)
        return token

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
        
    except jwt.InvalidSignatureError:
        raise HTTPException(status_code=404, detail="Invalid Token")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

def get_current_user(token: HTTPAuthorizationCredentials = Depends(security)):
    
    user = verify_token(token.credentials)
    return user

def verify_token(token: str):
    try:
        payload: dict = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
            issuer=settings.ISSUER,
            audience=settings.AUDIENCE)

        return payload
    
    except jwt.ImmatureSignatureError:
        raise HTTPException(status_code=404, detail="Invalid Token")
    
    except HTTPException as e:
        raise e
    except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")