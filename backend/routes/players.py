from fastapi import APIRouter, HTTPException
from models.player import PlayerCreate
from database import supabase

router = APIRouter()

@router.get("/{user_id}")
def get_player_profile(user_id: str):
    result = supabase.table("players").select("*").eq("user_id", user_id).single().execute()
    return result.data

@router.post("/create-profile", summary="Create a player profile for a user")
def create_player_profile(data: PlayerCreate):
    
    # Ensure the user exists
    user = supabase.table("users").select("*").eq("id", data.user_id).single().execute()
    if not user.data:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Insert into players table
    result = supabase.table("players").insert({
        "user_id": data.user_id,
        "first_name": data.first_name,
        "last_name": data.last_name,
        "gender": data.gender,
        "birthdate": data.birthdate,
        "country": data.country
    }).execute()
    
    return {
        "message": "Player profile created",
        "player": result.data[0]
    }
