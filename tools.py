import json
from datetime import date

from models import Task, TaskStatus
from task_manager import (
    create_task as create_task_record,
    get_tasks,
    complete_task as complete_task_record
)



def task_to_dict(task: Task) -> dict:
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "due_date": (
            task.due_date.isoformat()
            if task.due_date else None
        ),
        "status": task.status.value
    }


def create_task(
    title: str,
    description: str = "",
    due_date: str | None = None
) -> str:

    parsed_date = (
        date.fromisoformat(due_date)
        if due_date else None
    )

    task = create_task_record(
        title=title,
        description=description,
        due_date=parsed_date
    )

    return json.dumps(task_to_dict(task))


def list_tasks(status: str | None = None) -> str:

    parsed_status = (
        TaskStatus(status)
        if status else None
    )

    tasks = get_tasks(parsed_status)

    return json.dumps(
        [task_to_dict(task) for task in tasks]
    )


def complete_task(task_id: int) -> str:

    task = complete_task_record(task_id)

    return json.dumps(task_to_dict(task))