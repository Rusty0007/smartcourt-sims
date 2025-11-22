from pydantic import BaseModel, EmailStr

class PlayerLogin(BaseModel):
    email: EmailStr
    password: str
