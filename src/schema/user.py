from pydantic import BaseModel, EmailStr, field_validator, Field, constr, model_validator
from typing import Optional, Any, List
from fastapi import UploadFile
from uuid import UUID
from src.utils.constants import Role
from src.utils.validators import check_valid_name, check_phone, check_password
import re

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    phone_no: Optional[str] = None

    _name = field_validator("name")(check_valid_name)
    _password = field_validator("password")(check_password)
    _phone = field_validator("phone_no")(check_phone)

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone_no: Optional[str] = None

    _name = field_validator("name")(check_valid_name)
    _phone = field_validator("phone_no")(check_phone)

    @model_validator(mode="after")
    def check_atleast_one_field(self):
        if not (self.name or self.email or self.phone_no):
            raise ValueError("At least one field (name, email, phone_no) must be chosen.")
        return self

class ChangePassword(BaseModel):
    current_password: str = Field(min_length=8)
    new_password: str = Field(min_length=8)
    confirm_new_password: str = Field(min_length=8)

    _password = field_validator("current_password", "new_password", "confirm_new_password")(check_password)

    @model_validator(mode='after')
    def check_passwords(self):
        if self.current_password == self.new_password:
            raise ValueError("New password cannot be the same as current password.")

        if self.new_password != self.confirm_new_password:
            raise ValueError("New password does not match. Enter again")

        return self

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    phone_no: Optional[str] = None

class OwnerResponse(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    phone_no: Optional[str] = None
    restaurant_num : int = None
    revenue: Optional[float] = None

    class Config:
        from_attributes = True