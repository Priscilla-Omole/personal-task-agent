from agents.decorators import tool

from tools import (
    create_task as create_task_impl,
    list_tasks as list_tasks_impl,
    complete_task as complete_task_impl
)


@tool
def create_task(
    title: str,
    description: str = "",
    due_date: str | None = None
) -> str:
    """
    Create a new task.

    Args:
        title: The title of the task.
        description: Additional details about the task.
        due_date: Optional due date in YYYY-MM-DD format.
    """
    return create_task_impl(
        title=title,
        description=description,
        due_date=due_date
    )


@tool
def list_tasks(status: str | None = None) -> str:
    """
    Retrieve tasks from the task manager.

    Args:
        status: Optional status filter. Use pending or completed.
    """
    return list_tasks_impl(status)


@tool
def complete_task(task_id: int) -> str:
    """
    Mark an existing task as completed.

    Args:
        task_id: The ID of the task to complete.
    """
    return complete_task_impl(task_id)