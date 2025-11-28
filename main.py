from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from src.utils.seed import seed_admin
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from src.schema.response import ErrorResponse, ModelResponse
from fastapi.responses import JSONResponse
from src.utils.scheduler import start_scheduler
from src.utils.middleware import ResponseMiddleware

from src.api.user import router as user_router
from src.api.auth import router as auth_router
from src.api.admin import router as admin_router
from src.api.restaurant import router as restaurant_admin
from src.api.dish import router as dish_router
from src.api.review import router as review_router


if __name__ == "main":
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        seed_admin()
        start_scheduler()
        yield

    app = FastAPI(title="Star_Meals", lifespan=lifespan)

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        response = ModelResponse(
            error=ErrorResponse(
                message="Validation Error",
                status_code=422,
                detail={"location": exc.errors()[0]["loc"][1], "msg": exc.errors()[0]["msg"]}
            )
        )
        return JSONResponse(status_code=422, content=response.model_dump())
    
    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        response = ModelResponse(
            error=ErrorResponse(
                message="Internal server error",
                status_code=500,
                detail=[{"field": "server", "message": str(exc)}]
            )
        )
        return JSONResponse(status_code=500, content=response.model_dump())

    origins = ["*"]

    app.add_middleware(ResponseMiddleware)

    app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    )

    app.include_router(user_router)
    app.include_router(auth_router)
    app.include_router(admin_router)
    app.include_router(restaurant_admin)
    app.include_router(dish_router)
    app.include_router(review_router)

    @app.get("/", response_model=dict)
    def root():
        return {"message": "Welcome to Star_Meals"}

