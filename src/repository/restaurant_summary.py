from src.models.restaurant_summary import RestaurantSummary
from sqlalchemy.orm import Session
from uuid import UUID
from datetime import datetime, date

class RestaurantSummaryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_restaurant_id(self, restaurant_id: UUID):
        db_summary = (self.db.query(RestaurantSummary)
                      .filter(RestaurantSummary.restaurant_id == restaurant_id).first())
        return db_summary
    
    def get_by_restaurant_id_and_date(self, restaurant_id: UUID, date: date):
        db_summary = (self.db.query(RestaurantSummary).filter
                      (RestaurantSummary.restaurant_id == restaurant_id and 
                       RestaurantSummary.date == date).first())
        return db_summary
    
    def add(self, restaurant_id: UUID, summary):
        db_summary = RestaurantSummary(restaurant_id = restaurant_id,
                                        date = date.today(),
                                        summary_text = summary,
                                        created_at = datetime.now())
        self.db.add(db_summary)
        self.db.commit()


    