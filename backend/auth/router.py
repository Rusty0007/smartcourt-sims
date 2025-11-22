from fastapi import APIRouter, HTTPException
from models.user import FullRegistration
from pydantic import BaseModel
from core.security import hash_password, verify_password
from core.jwt_handler import create_access_token
from models.login import PlayerLogin
from database import supabase

router = APIRouter()

VALID_ROLES = ["player", "club_admin", "organizer", "admin"]


# ============================================================
# REGISTER ACCOUNT (PLAYER, CLUB ADMIN, ORGANIZER, ADMIN)
# ============================================================
@router.post("/register_full")
def register_full(data: FullRegistration):

    # Validate role
    VALID_ROLES = ["player", "club_admin", "organizer", "admin"]
    if data.user.role not in VALID_ROLES:
        raise HTTPException(status_code=400, detail="Invalid role")

    # Check if email exists
    existing = supabase.table("users").select("email").eq("email", data.user.email).execute()
    if existing.data:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash password
    hashed_pw = hash_password(data.user.password)

    # Insert into USERS table
    user_insert = supabase.table("users").insert({
        "email": data.user.email,
        "password_hash": hashed_pw,
        "role": data.user.role,
        "first_name": data.user.first_name,
        "last_name": data.user.last_name,
        "gender": data.user.gender,
        "birthdate": data.user.birthdate,
        "phone_number": data.user.phone_number,
        "address": data.user.address
    }).execute()

    new_user_id = user_insert.data[0]["id"]

    # Insert into role table
    if data.user.role == "player":
        table = "player_profiles"
    elif data.user.role == "club_admin":
        table = "club_admin_profiles"
    elif data.user.role == "organizer":
        table = "organizer_profiles"
    elif data.user.role == "admin":
        table = "system_admin_profiles"

    # Add user_id to role payload
    role_payload = data.role_data
    role_payload["user_id"] = new_user_id

    supabase.table(table).insert(role_payload).execute()

    return {"message": "Registration successful", "user_id": new_user_id}



# ============================================================
# PLAYER LOGIN
# ============================================================


class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/login")
def login_user(data: LoginRequest):
    # Get user from database
    user = supabase.table("users").select("*").eq("email", data.email).single().execute()

    if not user.data:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    # Verify password
    if not verify_password(data.password, user.data["password_hash"]):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    # Generate JWT token
    token = create_access_token({"sub": user.data["id"], "role": user.data["role"]})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.data["id"],
            "email": user.data["email"],
            "role": user.data["role"],
            "first_name": user.data["first_name"],
            "last_name": user.data["last_name"]
        }
    }