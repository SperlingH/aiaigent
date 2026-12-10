import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes the file in the specified path to the working directory. Allows to provide the arguments for this file.",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to execute, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "strings"},
                    "description": "Arguments provided as strings for the file execution. You can provide no arguments.",
                },
            },
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if args:
            command.extend(args)

        p = subprocess.run(
                command,
                cwd=os.path.dirname(target_dir),
                capture_output=True,
                text=True,
                timeout=30
                )

        out = ""
        if not p.returncode == 0:
            out += f"Process exited with code {p.returncode}"
        if not p.stdout and not p.stderr:
            out += "No output produced"
        else:
            out += f"STDOUT: {p.stdout}"
            out += f"STDERR: {p.stderr}"
        return out

    except Exception as e:
        return f"Error: executing Python file: {e}"
