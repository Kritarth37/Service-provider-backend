from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String,Time,Boolean,Float
from datetime import time

class SlotModel(Base):
    __tablename__="slots"

    slot_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    start_time:Mapped[time]=mapped_column(Time,nullable=False)
    end_time:Mapped[time]=mapped_column(Time,nullable=False)
    base_price:Mapped[float]=mapped_column(Float,nullable=False)
    is_active:Mapped[bool]=mapped_column(Boolean,default=True)



