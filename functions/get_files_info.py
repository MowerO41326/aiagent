import os
from google.genai import types


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        files = []
        results = []
        contents = os.listdir(target_dir)
        for item in contents:
            name = item
            file_size = os.path.getsize(target_dir + "/" + item)
            is_dir = os.path.isdir(target_dir + "/" + item)
            files.append((name, file_size, is_dir))

        for name, file_size, is_dir in files:
            results.append(f"  - {name}: file_size={file_size} bytes, is_dir={is_dir}")

        return "\n".join(results)
        
    except Exception as e:
        return f"Error listing files: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="List files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
