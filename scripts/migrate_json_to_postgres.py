
import json
from pathlib import Path

from sqlalchemy import select, text

from storage.database import SessionLocal
from storage.models import Note, Task

PROJECT_ROOT = Path(__file__).resolve().parent.parent

NOTES_FILE = PROJECT_ROOT / "data" / "notes.json"
TASKS_FILE = PROJECT_ROOT / "data" / "tasks.json"


def load_json(file_path: Path) -> list:
    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise TypeError(f"Invalid JSON structure: {file_path}")

    return data


def migrate_json_data() -> None:
    notes_data = load_json(NOTES_FILE)
    tasks_data = load_json(TASKS_FILE)

    notes = [
        Note(
            id=item["id"],
            text=item["text"],
        )
        for item in notes_data
    ]

    tasks = [
        Task(
            id=item["id"],
            title=item["title"],
            completed=item["completed"],
        )
        for item in tasks_data
    ]

    with SessionLocal.begin() as session:

        # Prevent duplicate imports
        if session.scalar(select(Note.id).limit(1)) is not None:
            raise RuntimeError("Notes table is not empty.")

        if session.scalar(select(Task.id).limit(1)) is not None:
            raise RuntimeError("Tasks table is not empty.")

        # Import JSON records
        session.add_all(notes)
        session.add_all(tasks)

        session.flush()

        # Synchronize PostgreSQL ID sequences
        session.execute(text("""
            SELECT setval(
                pg_get_serial_sequence('notes', 'id'),
                COALESCE(MAX(id), 1),
                MAX(id) IS NOT NULL
            )
            FROM notes
        """))

        session.execute(text("""
            SELECT setval(
                pg_get_serial_sequence('tasks', 'id'),
                COALESCE(MAX(id), 1),
                MAX(id) IS NOT NULL
            )
            FROM tasks
        """))

    print(f"Imported {len(notes)} notes successfully.")
    print(f"Imported {len(tasks)} tasks successfully.")


if __name__ == "__main__":
    migrate_json_data()
