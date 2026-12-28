from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String,Float

class ServiceCategoryModel(Base):

    __tablename__="service_category"

    category_id:Mapped[int]=mapped_column(Integer,autoincrement=True,primary_key=True,nullable=False)
    name:Mapped[str]=mapped_column(String,nullable=False)
    description:Mapped[str]=mapped_column(String,nullable=True)
    starting_price:Mapped[str]=mapped_column(Float,default=0.0)
    image:Mapped[str]=mapped_column(String,nullable=True)

    


