import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        abs_working_directory = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))

        valid_target_file = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory

        if valid_target_file == False:
            return(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isfile(target_file) == False:
            return(f'Error: File not found or is not a regular file: "{file_path}"')

        with open(target_file, "r") as f:
            content = f.read(MAX_CHARS)
            extra = f.read(1)


            if extra:
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read",
            ),
        },
        required=["file_path"],
    ),
)
