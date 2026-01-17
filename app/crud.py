from pydantic import AnyUrl
from sqlalchemy.orm import Session

from app.db_models import ShortURL


def get_by_original_url(db: Session, original_url: AnyUrl) -> ShortURL:
    row = db.query(ShortURL).filter(ShortURL.original_url == str(original_url)).first()
    return row


def get_by_short_code(db: Session, short_code: str) -> ShortURL:
    row = db.query(ShortURL).filter(ShortURL.short_code == short_code).first()
    return row


def create_short_url(db: Session, original_url: AnyUrl, short_code: str) -> ShortURL:
    row = ShortURL(original_url=str(original_url), short_code=short_code)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
