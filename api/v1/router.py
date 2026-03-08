from fastapi import APIRouter
from api.v1.user.user_routes import api_router as user_api_router

api_router = APIRouter()

api_router.include_router(user_api_router, prefix="/users", tags=["Users"])