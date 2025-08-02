from beanie import Document

class Message(Document):
    chat_id: str
    message_id: str
    message_body: str

    class Settings:
        name = "messages"
