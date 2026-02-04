import os
from google.genai import types

def write_file(working_directory, file_path, content):

    try:
        abs_working_directory = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))

        valid_target_file = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory

        if valid_target_file == False:
            return(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_file) == True:
            return(f'Error: Cannot write to "{file_path}" as it is a directory')

        parent_dir = os.path.dirname(target_file)

        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        with open(target_file, "w", encoding="utf-8") as f:
            f.write(content)

        return(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except Exception as e:
        return(f'Error: Failed to write content to "{file_path}": {e}')

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes new text into a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to overwrite",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text that will be written into the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
