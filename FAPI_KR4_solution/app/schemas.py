from typing import Optional
from pydantic import BaseModel, EmailStr, Field, conint, constr

class ErrorResponse(BaseModel):
    error_code: str
    message: str

class ProductCreate(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    count: int = Field(ge=0)
    description: str = Field(min_length=1, max_length=500)

class ProductOut(ProductCreate):
    id: int

    model_config = {"from_attributes": True}

class ValidationUser(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"

class MemoryUserIn(BaseModel):
    username: str
    age: int

class MemoryUserOut(BaseModel):
    id: int
    username: str
    age: int

class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=500)

class TodoUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=500)
    completed: bool

class TodoOut(BaseModel):
    id: int
    title: str
    description: str
    completed: bool

    model_config = {"from_attributes": True}
