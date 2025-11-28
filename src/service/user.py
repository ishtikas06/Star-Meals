from sqlalchemy.orm import Session
from fastapi import HTTPException, UploadFile
from uuid import UUID
from src.repository.user import UserRepository
from src.repository.restaurant import RestaurantRepository
from src.schema.user import UserCreate, UserUpdate, ChangePassword, OwnerResponse
from src.utils.utility_functions import hash_password, verify_hash_password, upload_image
from src.service.restaurant import RestaurantService

class UserService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(self.db)
        self.restaurant_repo = RestaurantRepository(self.db)
        self.restaurant_service = RestaurantService(self.db)

    async def register_customer(self, user: UserCreate):
        try:
            db_user = self.repo.get_user_by_email(user.email)
            if db_user:
                raise HTTPException(status_code=409, detail="User already exists")
            user.password = hash_password(user.password.strip())
            user.name = user.name.strip()
            db_user = self.repo.add_customer(user)
            return db_user
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    async def register_owner(self, user: UserCreate):
        try:
            db_user = self.repo.get_user_by_email(user.email)
            if db_user:
                raise HTTPException(status_code=409, detail="User already exists")
            user.password = hash_password(user.password)
            db_user = self.repo.add_owner(user)
            return db_user
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
    def get_all_owners(self):
        try:
            db_users = self.repo.get_all()
            owners = {}
            for user in db_users:
                db_restaurants = self.restaurant_repo.get_by_owner_id(user.id)
                revenue = 0
                for restaurant in db_restaurants:
                    revenue += self.restaurant_service.get_revenue(restaurant.id)
                owners[str(user.id)] = {"name" : user.name,
                                       "email" : user.email,
                                       "phone_no" : user.phone_no,
                                       "restaurant_count" : len(user.restaurants),
                                       "revenue" : revenue}
                
            return owners
        
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
    
    def get_by_email(self, email: str):
        try:
            return self.repo.get_user_by_email(email)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def get_by_id(self, user_id: UUID):
        try:
            return self.repo.get_user_by_id(user_id)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def get_owner_by_id(self, user_id: UUID):
        try:
            db_user = self.repo.get_user_by_id(user_id)
            if not db_user:
                raise HTTPException(status_code=404, detail="User doesn't exists")
            restaurants = self.restaurant_repo.get_by_owner_id(db_user.id)
            owner_revenue = 0
            if restaurants:
                for restaurant in restaurants:
                    owner_revenue += self.restaurant_service.get_revenue(restaurant.id)
            owner = OwnerResponse(id =db_user.id,
                                    name = db_user.name,
                                    email = db_user.email,
                                    phone_no = db_user.phone_no,
                                    restaurants=restaurants if restaurants else None,
                                    revenue= owner_revenue)
            return owner
        except Exception as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
 
    def update(self, id: UUID, user: UserUpdate):
        try: 
            db_user = self.repo.get_user_by_id(id)
            if not db_user:
                raise HTTPException(status_code=404, detail="User not found")
            if user.name is not None:
                db_user.name = user.name.strip()
            if user.email is not None:
                db_user.email = user.email.strip()
            if user.phone_no is not None:
                db_user.phone_no = user.phone_no.strip()
            self.repo.update(db_user)
            return db_user
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    def change_password(self, id: UUID, password_update: ChangePassword):
        try:
            db_user = self.repo.get_user_by_id(id)
            if not db_user:
                raise HTTPException(status_code=404, detail="User not found")
            if verify_hash_password(password_update.current_password, db_user.password):
                db_user.password = hash_password(password_update.new_password)
                self.repo.update(db_user)
                return db_user
            raise HTTPException(status_code=401, detail="Incorrect password")
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
        
    async def upload_file(self, id: UUID, image: UploadFile):
        try:
            db_user = self.repo.get_user_by_id(id)
            if not db_user:
                raise HTTPException(status_code=404, detail="User not found")
            url = await upload_image(image)
            db_user.image = url
            self.repo.add_image()
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

    def delete(self, id: UUID):
        try:
            db_user = self.repo.get_user_by_id(id)
            if not db_user:
                raise HTTPException(status_code=404, detail="User not found")
            self.repo.delete(id)
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
