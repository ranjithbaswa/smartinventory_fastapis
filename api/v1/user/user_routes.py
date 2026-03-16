from fastapi import FastAPI, APIRouter, Depends, status, HTTPException 

api_router = APIRouter(prefix="/users", tags=["Users"])

@api_router.get("/test")
async def get_users():
  return {"message" : "Testing users"}

@api_router.post("/create")
async def create_user():
   return {"message" : "User created"}