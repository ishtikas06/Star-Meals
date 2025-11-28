from sqlalchemy import CheckConstraint, Column, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
import uuid

class RestaurantReview(Base):
    __tablename__ = "restaurant_reviews"

    id = Column(UUID  (as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    restaurant_id = Column(UUID(as_uuid=True), ForeignKey("restaurants.id"), nullable=False)

    ambience = Column(Float, CheckConstraint("ambience BETWEEN 1 AND 5"))
    service = Column(Float, CheckConstraint("service BETWEEN 1 AND 5"))
    cleanliness = Column(Float, CheckConstraint("cleanliness BETWEEN 1 AND 5"))
    food = Column(Float, CheckConstraint("food BETWEEN 1 AND 5"))
    feedback = Column(String)

    user = relationship("User", back_populates="restaurant_reviews")
    restaurant = relationship("Restaurant", back_populates="reviews")