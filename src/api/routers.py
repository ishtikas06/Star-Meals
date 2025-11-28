from fastapi import APIRouter

from src.api.user import router as user_router
from src.api.auth import router as auth_router
from src.api.admin import router as admin_router
from src.api.restaurant import router as restaurant_router
from src.api.dish import router as dish_router
from src.api.review import router as review_router

routers = APIRouter()
router_list = [user_router, auth_router, admin_router,
           restaurant_router, dish_router, review_router]

for router in router_list:
    router.tags = routers.tags.append("v1")
    routers.include_router(router)