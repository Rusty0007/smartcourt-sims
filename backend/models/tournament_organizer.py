from pydantic import BaseModel
from typing import Optional

class OrganizerCreate(BaseModel):
    user_id: str
    first_name: str
    last_name: str
    phone: Optional[str] = None
    organization: Optional[str] = None
