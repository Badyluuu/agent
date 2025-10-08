import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites the contents of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the file inside the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the file.",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        # Build full path
        full_path = os.path.join(working_directory, file_path)

        # Normalize paths
        abs_working = os.path.abspath(working_directory)
        abs_target = os.path.abspath(full_path)

        # Ensure target stays inside working_directory
        if not abs_target.startswith(abs_working):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Ensure parent directories exist
        os.makedirs(os.path.dirname(abs_target), exist_ok=True)

        # Write content to file (overwrite mode)
        with open(abs_target, "w", encoding="utf-8") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
