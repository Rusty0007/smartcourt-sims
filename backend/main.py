from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import supabase
from fastapi import HTTPException


app = FastAPI(
    title="SIMS API",
    description="Racket Sports Intelligent Management System Backend",
    version="1.0.0"
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
    
from auth.router import router as auth_router
from routes.players import router as players_router
from routes.tournaments import router as tournaments_router
from routes.club_admin import router as club_admin_router

app.include_router(players_router, prefix="/players", tags=["Players"])
app.include_router(tournaments_router, prefix="/tournaments", tags=["Tournaments"])
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(club_admin_router, prefix="/club_admin")