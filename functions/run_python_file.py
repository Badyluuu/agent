import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the Python file to execute.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional arguments to pass to the Python file.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=[]):
    try:
        # Build full path
        full_path = os.path.join(working_directory, file_path)

        # Normalize paths
        abs_working = os.path.abspath(working_directory)
        abs_target = os.path.abspath(full_path)

        # Ensure target stays inside working_directory
        if not abs_target.startswith(abs_working):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check existence
        if not os.path.exists(abs_target):
            return f'Error: File "{file_path}" not found.'

        # Must be a Python file
        if not abs_target.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        # Run the file
        completed = subprocess.run(
            ["python3", abs_target] + args,
            cwd=abs_working,
            capture_output=True,
            text=True,
            timeout=30
        )

        stdout = completed.stdout.strip()
        stderr = completed.stderr.strip()
        output_lines = []

        if stdout:
            output_lines.append(f"STDOUT:\n{stdout}")
        if stderr:
            output_lines.append(f"STDERR:\n{stderr}")
        if completed.returncode != 0:
            output_lines.append(f"Process exited with code {completed.returncode}")
        if not output_lines:
            return "No output produced."

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: executing Python file: {e}"
