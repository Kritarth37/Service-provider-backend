from app.database.base import Base
from sqlalchemy.orm import mapped_column, Mapped,relationship
from sqlalchemy import Integer,String,Boolean

class UserModel(Base):
    __tablename__="users"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    email:Mapped[str]=mapped_column(String,unique=True,nullable=False)
    password:Mapped[str]=mapped_column(String,nullable=False)
    name:Mapped[str]=mapped_column(String,nullable=False)
    country_code:Mapped[int]=mapped_column(Integer,nullable=False)
    phone:Mapped[int]=mapped_column(Integer,nullable=False)
    role:Mapped[str]=mapped_column(String,default="customer")
    is_active:Mapped[bool]=mapped_column(Boolean,default=True)
    profile_image:Mapped[str]=mapped_column(String,nullable=True)
    serviceProvider:Mapped["ServiceProviderModel"]=relationship(
        back_populates="user"
    )
