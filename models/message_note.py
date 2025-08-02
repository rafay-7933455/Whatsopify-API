from beanie import Document
from typing import List
from models.note_model import NoteModel

class MessageNote(Document):
    message_id: str
    message_note: List[NoteModel]

    class Settings:
        name = "message_notes"
