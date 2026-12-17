from fastapi import APIRouter
from backend.routers import profile,users

main_router = APIRouter()
main_router.include_router(profile.router)
main_router.include_router(users.router)