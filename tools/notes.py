
from sqlalchemy import select

from storage.database import SessionLocal
from storage.models import Note


def load_notes() -> list:
    with SessionLocal() as session:
        notes = session.scalars(
            select(Note).order_by(Note.id)
        ).all()

        return [
            {
                "id": note.id,
                "text": note.text,
            }
            for note in notes
        ]


def save_note(text: str) -> str:
    with SessionLocal.begin() as session:
        session.add(Note(text=text))

    return "Note saved successfully."


def read_notes() -> list:
    return load_notes()


save_note_tool = {
    "type": "function",
    "name": "save_note",
    "description": "Save a note for the user.",
    "parameters": {
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The note text to save",
            }
        },
        "required": ["text"],
        "additionalProperties": False,
    },
}


read_notes_tool = {
    "type": "function",
    "name": "read_notes",
    "description": "Read all saved notes.",
    "parameters": {
        "type": "object",
        "properties": {},
        "additionalProperties": False,
    },
}


TOOLS = {
    "save_note": save_note,
    "read_notes": read_notes,
}


TOOL_SCHEMAS = [
    save_note_tool,
    read_notes_tool,
]
