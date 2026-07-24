from app.core.config import settings
from app.core.database import Base

from app.models.product import Product
from app.models.order import Order
from app.models.order_item import OrderItem

target_metadata = Base.metadata

config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL,
)