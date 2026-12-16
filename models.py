from enum import Enum
from dataclasses import dataclass
from datetime import date

class TaskStatus(str, Enum):
    PENDING = 'pending'
    COMPLETED = 'completed'

@dataclass
class Task:
    title: str
    description: str = ""
    due_date: date | None = None
    status: TaskStatus= TaskStatus.PENDING
    id: int | None = None

    def __post_init__(self):
        self.title = self.title.strip()

        if not self.title:
            raise ValueError("Task title cannot be empty")