from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime

class NoteModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    text: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
