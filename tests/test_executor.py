from core.executor import Executor

executor = Executor()

print("===== TOOL =====")

tool_plan = {
    "type": "tool",
    "steps": [
        "echo Hello"
    ]
}

print(executor.execute(tool_plan))

print()

print("===== MULTI =====")

multi_plan = {
    "type": "multi",
    "steps": [
        "pwd",
        "whoami",
        "ls"
    ]
}

print(executor.execute(multi_plan))
