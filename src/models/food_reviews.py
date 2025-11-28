from sqlalchemy import CheckConstraint, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
import uuid

class FoodReview(Base):
    __tablename__ = "food_reviews"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    dish_id = Column(UUID(as_uuid=True), ForeignKey("dishes.id"), nullable=False)

    rating = Column(Float, CheckConstraint("rating BETWEEN 1 AND 5"))
    feedback = Column(String, nullable=True)
    quantity = Column(Integer, nullable=False, default=1)

    user = relationship("User", back_populates="food_reviews")
    dish = relationship("Dish", back_populates="food_reviews")