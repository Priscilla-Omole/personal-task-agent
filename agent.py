from agents import Agent

from agent_tools import (
    create_task,
    list_tasks,
    complete_task
)


task_agent = Agent(
    name="Personal Task Agent",

    instructions="""
    You are a personal task management assistant.

    Your responsibilities are:

    1. Create tasks when requested.
    2. Retrieve tasks when requested.
    3. Complete tasks when requested.

    Always use the available tools to interact with tasks.
    Never invent task IDs or claim an operation succeeded
    unless the tool confirms it.

    Ask the user for clarification when required information
    is missing or ambiguous.

    Be concise and helpful.
    """,

    tools=[
        create_task,
        list_tasks,
        complete_task
    ]
)