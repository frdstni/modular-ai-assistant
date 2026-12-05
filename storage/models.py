
from sqlalchemy import Boolean, Column, Integer, Text, false

from storage.database import Base


class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    text = Column(Text, nullable=False)


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(Text, nullable=False)
    completed = Column(
        Boolean,
        nullable=False,
        default=False,
        server_default=false(),
    )
