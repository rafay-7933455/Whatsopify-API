from beanie import Document
from typing import List
from models.note_model import NoteModel

class ChatNote(Document):
    chat_id: str
    chat_note: List[NoteModel]

    class Settings:
        name = "chat_notes"
