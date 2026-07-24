from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.database import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(255))

    description: Mapped[str] = mapped_column(String)

    price: Mapped[float] = mapped_column(Float)

    image_url: Mapped[str] = mapped_column(String)

    stock: Mapped[int] = mapped_column(Integer)