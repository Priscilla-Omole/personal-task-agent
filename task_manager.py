from datetime import date
from models import Task, TaskStatus
import sqlite3

from database import get_connection

def _row_to_task(row: sqlite3.Row) -> Task:
    due_date = (
        date.fromisoformat(row["due_date"])
        if row["due_date"] else None
    )
    return Task(
        id= row["id"],
        title=row["title"],
        description=row["description"],
        due_date=due_date,
        status=TaskStatus(row["status"])
    )

def create_task(title: str, description: str = "", due_date: date | None = None) -> Task:

    task = Task(
        title=title,
        description=description,
        due_date=due_date
    )
    connection = get_connection()
    try:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, description, due_date, status)
            VALUES (?, ?, ?, ?)
            """,
            (
                task.title,
                task.description,
                task.due_date.isoformat() if task.due_date else None,
                task.status.value
            )
        )

        connection.commit()

        task.id = cursor.lastrowid

        return task

    finally:
        connection.close()


def get_tasks(
    status: TaskStatus | None = None
) -> list[Task]:

    connection = get_connection()

    try:
        if status is None:
            rows = connection.execute(
                "SELECT * FROM tasks ORDER BY id"
            ).fetchall()

        else:
            rows = connection.execute(
                "SELECT * FROM tasks WHERE status = ? ORDER BY id",
                (status.value,)
            ).fetchall()

        return [_row_to_task(row) for row in rows]

    finally:
        connection.close()

def get_task(task_id: int) -> Task:
    connection = get_connection()

    try:
        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if row is None:
            raise ValueError(f"Task {task_id} was not found.")

        return _row_to_task(row)

    finally:
        connection.close()


def complete_task(task_id: int) -> Task:

    connection = get_connection()

    try:
        cursor = connection.execute(
            "UPDATE tasks SET status = ? WHERE id = ?",
            (TaskStatus.COMPLETED.value, task_id)
        )

        if cursor.rowcount == 0:
            raise ValueError(f"Task {task_id} was not found.")

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        connection.commit()

        return _row_to_task(row)

    finally:
        connection.close()