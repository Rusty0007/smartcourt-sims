from fastapi import APIRouter
from database import supabase

router = APIRouter()

@router.get("/")
def list_bookings():
    return supabase.table("bookings").select("*").execute().data
