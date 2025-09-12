from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(...)
    password: str = Field(...)

class UserResponse(UserBase):
    id: int
    username: str
    is_active: bool
