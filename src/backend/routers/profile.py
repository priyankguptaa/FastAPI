from fastapi import APIRouter

router = APIRouter(prefix="/profiles")

@router.get("/")
def get_profiles():
    return {"message": "User profiles"}