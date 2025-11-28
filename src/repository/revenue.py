from sqlalchemy.orm import Session
from uuid import UUID
from src.models.revenue import RestaurantRevenue

class RevenueRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, restaurant_id: UUID, amount: float):
        
        db_revenue = RestaurantRevenue(restaurant_id = restaurant_id,
                                      amount = amount)
    
        self.db.add(db_revenue)
        self.db.commit()