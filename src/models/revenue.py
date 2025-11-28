from sqlalchemy import Column, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
import uuid

class RestaurantRevenue(Base):
    __tablename__ = "restaurant_revenue"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    restaurant_id = Column(UUID(as_uuid=True), ForeignKey("restaurants.id"), nullable=False)
    amount = Column(DECIMAL(8, 2), nullable=False)

    restaurant = relationship("Restaurant", back_populates="revenues")