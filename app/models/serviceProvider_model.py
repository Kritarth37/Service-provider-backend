from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,Boolean,ForeignKey

class ServiceProviderModel(Base):
    __tablename__="serviceProvider"

    provider_id:Mapped[int]=mapped_column(Integer,unique=True,primary_key=True,autoincrement=True)
    user_id:Mapped[int]=mapped_column(Integer,ForeignKey("users.id"),nullable=False)
    user:Mapped["UserModel"]=relationship(
        back_populates="serviceProvider"
    )
    dob:Mapped[str]=mapped_column(String,nullable=True)
    address:Mapped[str]=mapped_column(String,nullable=True)
    bussiness_name:Mapped[str]=mapped_column(String,nullable=True)
    bussiness_type:Mapped[str]=mapped_column(String,nullable=True)
    bussiness_logo:Mapped[str]=mapped_column(String,nullable=True)
    bussiness_registration_number:Mapped[str]=mapped_column(String,nullable=True)
    mode_of_transport:Mapped[str]=mapped_column(String,nullable=True)
    rapid_response:Mapped[bool]=mapped_column(Boolean,default=False)
    is_available:Mapped[bool]=mapped_column(Boolean,default=False)
    vat_number:Mapped[str]=mapped_column(String,nullable=True)
    utr_number:Mapped[str]=mapped_column(String,nullable=True)
    location:Mapped["ProviderLocationModel"] = relationship(
        back_populates="provider",
        uselist=False,
        cascade="all, delete-orphan"
    )
    


