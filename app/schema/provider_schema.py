from pydantic import BaseModel,EmailStr
from typing import List

class UpdateProviderProfile(BaseModel):
    dob: str | None=None
    address: str | None=None
    bussiness_name: str | None=None
    bussiness_type: str | None=None
    bussiness_logo: str | None=None
    bussiness_registration_number: str | None=None
    mode_of_transport: str | None=None
    rapid_response: bool | None=None
    is_available: bool | None=None
    vat_number: str | None=None
    utr_number: str | None=None


class UserResponse(BaseModel):
    id:int
    email:EmailStr
    name:str
    country_code:int
    phone:int
    role:str


class UpdateSPProfileResponse(BaseModel):
    dob: str | None=None
    address: str | None=None
    bussiness_name: str | None=None
    bussiness_type: str | None=None
    bussiness_logo: str | None=None
    bussiness_registration_number: str | None=None
    mode_of_transport: str | None=None
    rapid_response: bool | None=None
    is_available: bool | None=None
    vat_number: str | None=None
    utr_number: str | None=None
    user_id:int 
    user: UserResponse

class UpdateResponse(BaseModel):
    data:UpdateSPProfileResponse
    message:str
    status:str


class addServices(BaseModel):
    services:List[int]

class LatLong(BaseModel):
    latitude: float
    longitude: float

class slot(BaseModel):
    slot_id:int
    day:int
    is_available:bool

    
class SlotsInput(BaseModel):
    slots:list[slot]


    