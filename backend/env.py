from app.core.database import Base
from app.core.config import settings

target_metadata = Base.metadata

config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL,
)
