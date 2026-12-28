from pydantic import BaseModel,EmailStr,Field,model_validator
from typing import Literal

class RegisterUser(BaseModel):
    email:EmailStr
    password:str=Field(min_length=8)
    name:str=Field(min_length=3)
    country_code:int
    phone:int
    role:Literal['customer','service_provider']

    @model_validator(mode="after")
    def validate_model(self):
        if not self.name.strip():
            raise ValueError("name cannot be empty string")
        
        return self
class RegisterUserResponse(BaseModel):
    id:int
    email:EmailStr
    name:str
    country_code:int
    phone:int
    role:str
    token:str | None=None

class RegisterResponse(BaseModel):
    data:RegisterUserResponse
    message:str
    status:str

class loginUser(BaseModel):
    email:EmailStr
    password:str







