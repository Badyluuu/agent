import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    try:
        # Build the full path
        full_path = os.path.join(working_directory, directory)

        # Normalize paths
        abs_working = os.path.abspath(working_directory)
        abs_target = os.path.abspath(full_path)

        # Ensure target stays inside working_directory
        if not abs_target.startswith(abs_working):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if it's a valid directory
        if not os.path.isdir(abs_target):
            return f'Error: "{directory}" is not a directory'

        # Build output string
        lines = []
        for entry in os.scandir(abs_target):
            try:
                is_dir = entry.is_dir()
                size = entry.stat().st_size
                lines.append(
                    f"- {entry.name}: file_size={size} bytes, is_dir={is_dir}"
                )
            except Exception as e:
                lines.append(f"- {entry.name}: Error: {e}")

        return "\n".join(lines)

    except Exception as e:
        return f"Error: {e}"