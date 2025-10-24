from pydantic import BaseModel
from typing import Optional

class Clothes(BaseModel):
    id: Optional[int] = None
    name: str
    category: Optional[str] = None
    season: Optional[str] = None
    photo_url: Optional[str] = None
