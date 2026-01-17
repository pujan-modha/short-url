from typing import cast

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import RedirectResponse, Response
from pydantic import AnyUrl
from sqlalchemy.orm import Session

from app.api_models import ShortenURLInput, ShortenURLOutput
from app.cache import LRUCache
from app.crud import get_by_short_code
from app.db import Base, engine, get_db
from app.services import create_short_url_service

app = FastAPI()
url_cache = LRUCache()
Base.metadata.create_all(bind=engine)


@app.post("/create")
def create_short_url_api(
    input: ShortenURLInput, db: Session = Depends(get_db)
) -> ShortenURLOutput:
    row = create_short_url_service(db, input.original_url)
    return ShortenURLOutput(
        original_url=cast(AnyUrl, row.original_url), short_code=row.short_code
    )


@app.get("/{short_code}")
def return_original_url_api(short_code: str, db: Session = Depends(get_db)) -> Response:
    cached = url_cache.get(short_code)
    if cached:
        return RedirectResponse(url=cached)
    row = get_by_short_code(db, short_code)
    if row:
        url_cache.set(short_code, str(row.original_url))
        return RedirectResponse(url=str(row.original_url))
    raise HTTPException(status_code=404, detail="short_code not found.")
