from models.chat_note import ChatNote
from models.note_model import NoteModel
from typing import Optional, List
from datetime import datetime

# 📥 Get all notes for a specific chat
async def get_chat_notes(chat_id: str) -> Optional[List[NoteModel]]:
    chat_doc = await ChatNote.find_one(ChatNote.chat_id == chat_id)
    if chat_doc:
        return chat_doc.chat_note
    return None

# ➕ Add a new note to a chat (auto ID based on current count)
async def add_chat_note(chat_id: str, note_text: str) -> Optional[NoteModel]:
    chat_doc = await ChatNote.find_one(ChatNote.chat_id == chat_id)

    if chat_doc:
        new_id = str(len(chat_doc.chat_note) + 1)
        new_note = NoteModel(id=new_id, text=note_text, timestamp=datetime.utcnow())
        chat_doc.chat_note.append(new_note)
        await chat_doc.save()
        return new_note
    else:
        new_note = NoteModel(id="1", text=note_text, timestamp=datetime.utcnow())
        new_chat = ChatNote(chat_id=chat_id, chat_note=[new_note])
        await new_chat.insert()
        return new_note

# ✏️ Edit an existing note by note_id
async def edit_chat_note_by_id(chat_id: str, note_id: str, new_text: str) -> bool:
    chat_doc = await ChatNote.find_one(ChatNote.chat_id == chat_id)
    if chat_doc:
        for note in chat_doc.chat_note:
            if note.id == note_id:
                note.text = new_text
                note.timestamp = datetime.utcnow()
                await chat_doc.save()
                return True
    return False

# ❌ Delete a specific note by note_id
async def delete_chat_note_by_id(chat_id: str, note_id: str) -> bool:
    chat_doc = await ChatNote.find_one(ChatNote.chat_id == chat_id)
    if chat_doc:
        original_count = len(chat_doc.chat_note)
        chat_doc.chat_note = [note for note in chat_doc.chat_note if note.id != note_id]
        if len(chat_doc.chat_note) < original_count:
            await chat_doc.save()
            return True
    return False

# 🔥 Delete all notes from all chats
async def delete_all_chat_notes() -> int:
    updated_count = 0
    async for chat_doc in ChatNote.find_all():
        if chat_doc.chat_note:
            chat_doc.chat_note = []
            await chat_doc.save()
            updated_count += 1
    return updated_count
