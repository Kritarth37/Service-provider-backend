from pydantic import BaseModel
from datetime import time

class addCategory(BaseModel):

    name:str
    description:str | None=None
    starting_price:float | None=None
    image:str | None=None


class addService(BaseModel):

    name:str
    description:str | None=None
    category_id:int
    image:str | None=None

class addNewSlot(BaseModel):
    
    start_time:time
    end_time:time
    base_price:float