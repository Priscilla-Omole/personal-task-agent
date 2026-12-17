from database import init_db
from tools import create_task, list_tasks, complete_task

init_db()

# Create
result = create_task(
    title="Learn AI agents",
    description="Study function calling",
    due_date="2026-12-20"
)

print("Created:")
print(result)

# List
print("\nAll tasks:")
print(list_tasks())

# Complete
print("\nCompleting task:")
print(complete_task(1))

# List completed tasks
print("\nCompleted tasks:")
print(list_tasks("completed"))