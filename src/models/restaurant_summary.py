from sqlalchemy import Column, String, Date, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid

class RestaurantSummary(Base):
    __tablename__ = "restaurant_summary"

    id = Column(UUID  (as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    restaurant_id = Column(UUID(as_uuid=True), ForeignKey("restaurants.id"), nullable=False)

    summary_text = Column(JSON, nullable=False)
    date = Column(Date, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), default=datetime.now)

    restaurant = relationship("Restaurant", back_populates="summary") 