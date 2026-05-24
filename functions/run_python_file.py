import os
import subprocess

from google.genai import types


def run_python_file(
        working_directory: str, file_path: str, args: list[str] | None = None
        ) -> str:

    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or it is not a regular file'
        if target_file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args is not None:
            command.extend(args)

        process = subprocess.run(command, capture_output=True, cwd=abs_working_dir, timeout=30, text=True)

        output_string = ""
        if process.returncode != 0:
            output_string += f"Process exited with code {process.returncode}\n"
        
        if len(process.stdout) == 0 and len(process.stderr) == 0:
            output_string += "No output produced"
        else:
            if len(process.stdout) > 0:
                output_string += f"STDOUT: {process.stdout}"
                if len(process.stderr) > 0:
                    output_string += "\n\n"
            if len(process.stderr) > 0:
                output_string += f"STDERR: {process.stderr}"
        
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory, with optional arguments.  Returns a string.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the desired Python file to be executed, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command-line arguments to be passed to the Python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single command-line argument.",
                ),
            ),
        },
        required = ["file_path"]
    ),
)
