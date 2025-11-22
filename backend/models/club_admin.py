from pydantic import BaseModel
from typing import Optional

class ClubAdminCreate(BaseModel):
    user_id: str
    first_name: str
    last_name: str
    phone: Optional[str] = None
    club_name: Optional[str] = None
