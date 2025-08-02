from models.message_note import MessageNote
from models.note_model import NoteModel
from typing import Optional, List
from datetime import datetime

# 📥 Get all notes for a specific message
async def get_message_notes(message_id: str) -> Optional[List[NoteModel]]:
    message_doc = await MessageNote.find_one(MessageNote.message_id == message_id)
    if message_doc:
        return message_doc.message_note
    return None

# ➕ Add a new note to a message (auto ID based on current count)
async def add_message_note(message_id: str, note_text: str) -> Optional[NoteModel]:
    message_doc = await MessageNote.find_one(MessageNote.message_id == message_id)

    if message_doc:
        new_id = str(len(message_doc.message_note) + 1)
        new_note = NoteModel(id=new_id, text=note_text, timestamp=datetime.now())
        message_doc.message_note.append(new_note)
        await message_doc.save()
        return new_note
    else:
        new_note = NoteModel(id="1", text=note_text, timestamp=datetime.now())
        new_doc = MessageNote(message_id=message_id, message_note=[new_note])
        await new_doc.insert()
        return new_note

# ✏️ Edit an existing note in a message by note_id
async def edit_message_note_by_id(message_id: str, note_id: str, new_text: str) -> bool:
    message_doc = await MessageNote.find_one(MessageNote.message_id == message_id)
    if message_doc:
        for note in message_doc.message_note:
            if note.id == note_id:
                note.text = new_text
                note.timestamp = datetime.now()
                await message_doc.save()
                return True
    return False

# ❌ Delete a specific note from a message by note_id
async def delete_message_note_by_id(message_id: str, note_id: str) -> bool:
    message_doc = await MessageNote.find_one(MessageNote.message_id == message_id)
    if message_doc:
        original_count = len(message_doc.message_note)
        message_doc.message_note = [note for note in message_doc.message_note if note.id != note_id]
        if len(message_doc.message_note) < original_count:
            await message_doc.save()
            return True
    return False

# 🔥 Delete all notes for all messages
async def delete_all_message_notes() -> int:
    updated_count = 0
    async for message_doc in MessageNote.find_all():
        if message_doc.message_note:
            message_doc.message_note = []
            await message_doc.save()
            updated_count += 1
    return updated_count
