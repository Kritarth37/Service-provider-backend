from app.database.base import Base
from sqlalchemy import Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship


class ProviderLocationModel(Base):

    __tablename__ = "provider_locations"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    provider_id: Mapped[int] = mapped_column(
        ForeignKey("serviceProvider.provider_id"),
        nullable=False,
        unique=True
    )

    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)

    provider:Mapped["ServiceProviderModel"] = relationship(
        back_populates="location"
    )