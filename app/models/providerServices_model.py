from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,ForeignKey,UniqueConstraint

class ProviderServicesModel(Base):

    __tablename__="provider_services"

    id:Mapped[int]=mapped_column(Integer,autoincrement=True,primary_key=True)
    provider_id:Mapped[int]=mapped_column(Integer,ForeignKey("serviceProvider.provider_id"),nullable=False)
    service_id:Mapped[int]=mapped_column(Integer,ForeignKey("services.service_id"),nullable=False)

    __table_args__ = (
        UniqueConstraint("provider_id", "service_id"),
    )