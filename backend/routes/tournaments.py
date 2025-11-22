from fastapi import APIRouter
from database import supabase

router = APIRouter()

@router.get("/")
def list_tournaments():
    return supabase.table("tournaments").select("*").execute().data
