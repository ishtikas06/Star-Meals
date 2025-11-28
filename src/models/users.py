from sqlalchemy import Column, String, Enum, Boolean
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
from src.utils.constants import Role
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    email = Column(String, index=True, nullable=False, unique=True)
    password = Column(String, nullable=False)
    role = Column(Enum(Role), nullable=False, default=Role.CUSTOMER)
    phone_no = Column(String, nullable=True, unique=True)
    image = Column(String, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)

    restaurants = relationship("Restaurant", back_populates="owner")
    restaurant_reviews = relationship("RestaurantReview", back_populates="user")
    food_reviews = relationship("FoodReview", back_populates="user")