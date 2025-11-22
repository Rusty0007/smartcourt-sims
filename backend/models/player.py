from pydantic import BaseModel
from typing import Optional

class PlayerCreate(BaseModel):
    user_id: str
    gender: Optional[str] = None
    birthdate: Optional[str] = None
    country: Optional[str] = None
    profile_picture_url: Optional[str] = None
