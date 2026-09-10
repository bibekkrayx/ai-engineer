from datetime import datetime, timezone

from pydantic import BaseModel, Field


class Contract(BaseModel):
    id: str | None = None
    filename: str
    original_name: str
    text_content: str
    page_count: int
    word_count: int
    uploaded_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
