from agent import task_agent

print("Agent:", task_agent.name)
print("\nAvailable tools:")

for agent_tool in task_agent.tools:
    print("\nName:", agent_tool.name)
    print("Description:", agent_tool.description)
    print("Input schema:", agent_tool.params_json_schema)