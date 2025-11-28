from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.repository.user import UserRepository
from src.schema.user import UserLogin
from src.utils.utility_functions import verify_hash_password
from src.auth.jwt_auth import create_access_token

class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(self.db)

    def login(self, user: UserLogin):
        try:
            db_user = self.repo.get_user_by_email(user.email)
            if not db_user:
                raise HTTPException(status_code=404, detail="User not found")
            if not verify_hash_password(user.password, db_user.password):
                raise HTTPException(status_code=401, detail="Invalid credentials")
            token = create_access_token(db_user)
            return token
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")


{"things_you_are_good_at": 
 "Service is one of the strong points of this restaurant, as mentioned in one of the reviews."
 " Additionally, some users may have enjoyed their experience at this restaurant, indicating "
 "that there are certain aspects that they are doing well.", 
 "things_you_are_lacking_at": 
 "Food quality seems to be a major issue, with one reviewer mentioning that the food was not "
 "good. This could be a significant area for improvement.", 
 "suggestions_for_improvement": "Focus on enhancing the quality of your food to meet customer"
 " expectations. Consider gathering feedback from customers to identify specific areas that need "
 "improvement. Additionally, maintain the good service standards to ensure a positive experience "
 "for customers."}