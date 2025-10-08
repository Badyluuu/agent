import os
from functions.config import MAX_FILE_LENGTH
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a file, truncated if it exceeds the maximum length, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the file inside the working directory.",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    try:
        # Build the full path
        full_path = os.path.join(working_directory, file_path)

        # Normalize paths
        abs_working = os.path.abspath(working_directory)
        abs_target = os.path.abspath(full_path)

        # Ensure target stays inside working_directory
        if not abs_target.startswith(abs_working):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if it's a file
        if not os.path.isfile(abs_target):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read file contents
        with open(abs_target, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()

        # Truncate if necessary
        if len(content) > MAX_FILE_LENGTH:
            content = content[:MAX_FILE_LENGTH] + f'\n[...File "{file_path}" truncated at {MAX_FILE_LENGTH} characters]'

        return content

    except Exception as e:
        return f"Error: {e}"