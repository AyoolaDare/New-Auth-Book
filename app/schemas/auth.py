from pydantic import BaseModel, EmailStr
import datetime
import uuid

class UserRegisterSchema(BaseModel):
    email: EmailStr
    password: str
    company_name: str
    full_name: str

class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str

class TokenSchema(BaseModel):
    user_id: uuid.UUID
    token: str
    expires_at: datetime.datetime

class RegisterResponseSchema(BaseModel):
    user_id: uuid.UUID
    token: str
    message: str
