from sqlalchemy import Column, String, Enum, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
from src.utils.constants import FoodCategory
import uuid

class Dish(Base):
    __tablename__ = "dishes"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    category = Column(Enum(FoodCategory), nullable=False)
    is_veg = Column(Boolean, nullable=False)
    image = Column(String, nullable=True)
    restaurant_id = Column(UUID(as_uuid=True), ForeignKey("restaurants.id"), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)

    restaurant = relationship("Restaurant", back_populates="dishes")
    food_reviews = relationship("FoodReview", back_populates="dish")
