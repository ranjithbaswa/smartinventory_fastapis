from fastapi import APIRouter
from api.v1.user.user_routes import api_router as user_api_router
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from fastapi import Depends
from asyncengine import get_db
api_router = APIRouter()

@api_router.get("/")
async def root():
    return {"message": "Hello World"}
    
@api_router.get("/db-test")
async def test_db_connection(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text("SELECT 1"))
    return {"message": "Database connected successfully"}

api_router.include_router(user_api_router, prefix="/users", tags=["Users"])