from pydantic import AnyUrl
from sqlalchemy.orm import Session

from app.crud import create_short_url, get_by_original_url, get_by_short_code
from app.db_models import ShortURL
from app.utils import generate_short_code


def generate_unique_short_code(db: Session) -> str:
    while True:
        short_code = generate_short_code()
        if not get_by_short_code(db, short_code):
            return short_code


def create_short_url_service(db: Session, original_url: AnyUrl) -> ShortURL:
    existing = get_by_original_url(db, original_url)
    if existing:
        return existing
    else:
        short_code = generate_unique_short_code(db)
        return create_short_url(db, original_url, short_code)
