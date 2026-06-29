import subprocess


class ShellTool:
    def run(self, command: str) -> str:
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True
            )

            output = result.stdout + result.stderr
            return output.strip()

        except Exception as e:
            return str(e)
