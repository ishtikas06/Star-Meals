from sqlalchemy import CheckConstraint, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from src.db.database import Base
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Image(Base):
    __tablename__ = 'images'

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    url = Column(String, nullable=False)
    restaurant_id = Column(UUID(as_uuid=True), ForeignKey('restaurants.id'), nullable=False)

    restaurant = relationship("Restaurant", back_populates="images")