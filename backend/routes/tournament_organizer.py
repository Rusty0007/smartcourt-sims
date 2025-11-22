from fastapi import APIRouter
from database import supabase

router = APIRouter()

@router.get("/{user_id}")
def get_organizer_profile(user_id: str):
    result = supabase.table("organizers").select("*").eq("user_id", user_id).single().execute()
    return result.data
