import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file ending with .py within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    valid_target_dir = (
        os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
    )

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if file_path.split(".")[1] != "py":
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file_path]

    if args is not None:
        command.extend(args)

    try:
        completed_process = subprocess.run(
            args=command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30.0,
        )

        output_str = ""
        return_code = completed_process.returncode
        if return_code != 0:
            output_str += f"Process exited with code {return_code}"

        if completed_process.stdout == "" and completed_process.stderr == "":
            output_str += "No output produced"
            return output_str

        output_str += (
            f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}"
        )
        return output_str

    except Exception as e:
        return f"Error: running subprocess: {e}"
