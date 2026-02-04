import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    try:
        abs_working_directory = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))

        valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory

        if valid_target_dir == False:
            return(f"Error: Cannot list {directory} as it is outside the permitted working directory")
        if os.path.isdir(target_dir) == False:
            return(f"Error: {directory} is not a directory")

        target_location = os.listdir(target_dir)

        list_findings = []
        separator = "\n"

        for item in target_location:
            item_name = f"{item}"
            item_size = (os.path.getsize((os.path.join(target_dir,item))))
            item_is_dir = (os.path.isdir((os.path.join(target_dir,item))))
            list_findings.append(f"- {item_name}: file_size={item_size}, is_dir={item_is_dir}")
        final_findings = separator.join(list_findings)
        return final_findings

    except Exception as e:
        return(f"Error: {e}")

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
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
