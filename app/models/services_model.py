from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,String,ForeignKey


class Services_Model(Base):
    __tablename__="services"

    service_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    name:Mapped[str]=mapped_column(String,nullable=False)
    category_id:Mapped[int]=mapped_column(Integer,ForeignKey("service_category.category_id"),nullable=False)
    description:Mapped[str]=mapped_column(String,nullable=True)
    image:Mapped[str]=mapped_column(String,nullable=True)
