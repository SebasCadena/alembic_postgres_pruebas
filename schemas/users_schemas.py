from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

# Lo que se recibe al CREAR un usuario
class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8)

# Lo que se recibe al ACTUALIZAR (todo opcional)
class UserUpdate(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=100)
    email: EmailStr | None = None
    is_active: bool | None = None

# Lo que se DEVUELVE por la API (nunca expones el password)
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}  # Permite leer desde objetos ORM