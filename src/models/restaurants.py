from sqlalchemy import Column, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)

    owner = relationship("User", back_populates="restaurants")
    dishes = relationship("Dish", back_populates="restaurant")
    reviews = relationship("RestaurantReview", back_populates="restaurant")
    revenues = relationship("RestaurantRevenue", back_populates="restaurant")
    images = relationship("Image", back_populates="restaurant", cascade="all, delete-orphan")
    summary = relationship("RestaurantSummary", back_populates="restaurant")