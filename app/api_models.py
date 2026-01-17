from pydantic import AnyUrl, BaseModel


class ShortenURLInput(BaseModel):
    original_url: AnyUrl


"""
ShortenURLProcess (used for mock_db) is now replaced by ShortURL (db_models).

class ShortenURLProcess(BaseModel):
    id: int
    original_url: AnyUrl
    short_code: str
    created_at: str
"""


class ShortenURLOutput(BaseModel):
    original_url: AnyUrl
    short_code: str
