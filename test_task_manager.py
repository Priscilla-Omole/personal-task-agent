from datetime import date

from database import init_db
from models import TaskStatus
from task_manager import create_task, get_tasks, get_task, complete_task


init_db()

task1 = create_task(
    title="Learn Python",
    description="Practise functions",
    due_date=date(2026, 12, 20)
)

task2 = create_task(
    title="Build AI agent",
    description="Learn function calling"
)

print("All tasks:")
print(get_tasks())

print("\nCompleting task 1:")
print(complete_task(task1.id))

print("\nPending tasks:")
print(get_tasks(TaskStatus.PENDING))

print("\nGet one task:")
print(get_task(task2.id))

print("\nCompleted tasks:")
print(get_tasks(TaskStatus.COMPLETED))