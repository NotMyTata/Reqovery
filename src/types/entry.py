from typing import TypedDict
from datetime import datetime


class EntryData(TypedDict):
    id: str
    p_path: str
    us_path: str
    progress: int = 0
    date: datetime
    model: str  