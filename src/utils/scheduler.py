from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
import asyncio
from datetime import date
from src.service.review import ReviewService
from src.service.restaurant import RestaurantService
from src.db.database import get_db
from src.repository.restaurant_summary import RestaurantSummaryRepository

scheduler = BackgroundScheduler()

def start_scheduler():
    scheduler.add_job(
        owner_feedback_job,
        CronTrigger(hour=8, minute=41),
        id="daily_owner_feedback",
        replace_existing=True
    )
    scheduler.start()


def owner_feedback_job():
    asyncio.run(run_get_owner_feedback_review())


async def run_get_owner_feedback_review():
    try:
        db = next(get_db())
        review_service = ReviewService(db)
        restaurant_service = RestaurantService(db)
        rest_summary_repo = RestaurantSummaryRepository(db)

        all_restaurants = review_service.repo.get_all_restaurant_reviews()

        for review in all_restaurants:
            owner_id = review.restaurant.owner_id
            restaurant_id = review.restaurant_id

            llm_response = await restaurant_service.get_summarized_feedback(restaurant_id, owner_id)

            if rest_summary_repo.get_by_restaurant_id_and_date(restaurant_id, date.today()):
                continue
            
            summary = rest_summary_repo.add(restaurant_id, llm_response)

    except Exception as e:
        raise e
