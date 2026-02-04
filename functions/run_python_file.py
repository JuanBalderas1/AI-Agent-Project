import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_directory = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))

        valid_target_file = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory

        if valid_target_file == False:
            return(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

        if os.path.isfile(target_file) == False:
            return(f'Error: "{file_path}" does not exist or is not a regular file')

        if os.path.splitext(target_file)[1].lower() != ".py":
            return(f'Error: "{file_path}" is not a Python file')

        command = ["python", target_file]

        if args is not None:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=abs_working_directory,
            capture_output=True,
            text=True,
            timeout=30,
        )

        parts = []
        if result.returncode != 0:
            parts.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            parts.append("No output produced")
        else:
            if result.stdout:
                parts.append(f"STDOUT:{result.stdout}")
            if result.stderr:
                parts.append(f"STDERR:{result.stderr}")

        output = "\n".join(parts)
        return output
    except Exception as e:
        return(f"Error: executing Python file: {e}")

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional command-line arguments to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Single command-line argument",
                ),
            ),
        },
        required=["file_path"],
    ),
)
