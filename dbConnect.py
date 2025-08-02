# Database Connection
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from models.message import Message
from models.message_note import MessageNote
from models.chat_note import ChatNote

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
async def init_db():
    print("✔️ MongoDB connected with Beanie.")
    client = AsyncIOMotorClient(MONGO_URI)
    db = client["whatsopify"]
    await init_beanie(
        database=db,
        document_models=[Message, MessageNote, ChatNote]
    )