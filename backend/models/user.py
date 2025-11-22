from pydantic import BaseModel
from typing import Optional, Dict, Any

class UserCore(BaseModel):
    email: str
    password: str
    role: str
    first_name: str
    last_name: str
    gender: Optional[str]
    birthdate: Optional[str]
    phone_number: Optional[str]
    address: Optional[str]

class FullRegistration(BaseModel):
    user: UserCore
    role_data: Dict[str, Any]
