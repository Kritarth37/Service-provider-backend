from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer,Boolean,ForeignKey

class ProviderSlotModel(Base):
    __tablename__="provider_slots"

    id:Mapped[int]=mapped_column(Integer,primary_key=True,nullable=False,autoincrement=True)
    provider_id: Mapped[int] = mapped_column(Integer,
        ForeignKey("serviceProvider.provider_id"),
        nullable=False
    )

    slot_id: Mapped[int] = mapped_column(Integer,
        ForeignKey("slots.slot_id"),
        nullable=False
    )

    day_of_week: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    is_available: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )