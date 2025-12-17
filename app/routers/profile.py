from fastapi import APIRouter, Depends
from services.auth import get_current_user

router = APIRouter(prefix="/profile", tags=["Profile"])

@router.get("/me")
async def get_profile(current_user: dict = Depends(get_current_user)):
    """
    Protected endpoint that returns the current user's profile.
    Requires valid Keycloak authentication token.
    """
    return {
        "user_id": current_user["user_id"],
        "username": current_user["username"],
        "email": current_user["email"],
        "roles": current_user["roles"]
    }