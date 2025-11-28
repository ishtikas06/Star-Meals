from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from src.models.users import User
from src.schema.user import UserCreate, UserUpdate, UserResponse
from src.utils.constants import Role

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def add_customer(self, user: UserCreate):
        db_user = User(name = user.name,
                        email = user.email,
                        password = user.password,
                        phone_no = user.phone_no
                        )
    
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def add_owner(self, user: UserCreate):
        db_user = User(name = user.name,
                        email = user.email,
                        password = user.password,
                        role = Role.OWNER,
                        phone_no = user.phone_no,
                        )
    
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def get_all(self):
        db_users = self.db.query(User).filter(User.role == Role.OWNER).all()
        return db_users
    
    def get_user_by_id(self, id: UUID):
        return self.db.query(User).filter(User.id == id).first()
    
    def get_user_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()
    
    def update(self, db_user: User):
        self.db.commit()
        self.db.refresh(db_user)
        return db_user  
    
    def add_image(self, ):
        self.db.commit()

    def delete(self, id: UUID):
        db_user = self.db.query(User).filter(User.id == id).first()
        db_user.is_active = False
        self.db.commit()