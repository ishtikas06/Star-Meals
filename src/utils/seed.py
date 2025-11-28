from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.db.database import SessionLocal
from src.models.users import User
from src.utils.constants import Role
from src.utils.utility_functions import hash_password
import uuid

def seed_admin():
    db: Session = SessionLocal()

    existing = db.query(User).filter(User.role == Role.ADMIN).first()
    if existing:
        {"message": "Admin already exist"}
        return

    admin = User(
        name="Aniruddha",
        email="aniruddha@gmail.com",
        password=hash_password("12345678"), 
        role=Role.ADMIN,
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)