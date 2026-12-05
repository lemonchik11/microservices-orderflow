from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CurrentUser(BaseModel):
    id: str
    email: EmailStr



"""Order schemas"""
class OrderItemCreateSchema(BaseModel):
    product_id: str
    quantity: int


class OrderCreateSchema(BaseModel):
    user_id: str | None = None
    items: list[OrderItemCreateSchema]



"""Auth schemas"""
class CredentialBase(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UserRegister(CredentialBase):
    pass


class UserLogin(CredentialBase):
    pass


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    email: EmailStr


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = 'bearer'
    user: UserRead