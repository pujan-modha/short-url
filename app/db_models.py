from datetime import datetime, timezone

from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class ShortURL(Base):
    __tablename__ = "short_urls"

    id: Mapped[int] = mapped_column(primary_key=True)
    original_url: Mapped[str] = mapped_column(unique=True, index=True)
    short_code: Mapped[str] = mapped_column(unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now(timezone.utc))
