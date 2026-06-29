from tools.shell import ShellTool


class Executor:
    def __init__(self):
        self.shell = ShellTool()

    def execute(self, plan):

        plan_type = plan["type"]
        steps = plan["steps"]

        if plan_type == "chat":
            return None

        if plan_type == "tool":
            command = steps[0]

            return {
                "commands": [
                    {
                        "command": command,
                        "output": self.shell.run(command)
                    }
                ]
            }

        if plan_type == "multi":

            results = []

            for command in steps:
                results.append(
                    {
                        "command": command,
                        "output": self.shell.run(command)
                    }
                )

            return {
                "commands": results
            }

        return None
