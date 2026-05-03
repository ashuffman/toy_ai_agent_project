# functions/get_files_info.py
import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir: # ensures agent is only working where it's allowed
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir): # ensure that the directory is ACTUALLY a directory
        return f'Error: "{directory}" is not a directory'
    result = ""
    for item in os.listdir(target_dir):
        try:
            path = os.path.normpath(os.path.join(target_dir, item))
            name = item
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
        except Exception as e:
            return f"Error encountered: {e}"
        info_str = f"- {name}: file_size={size} bytes, is_dir={is_dir}"
        if result == "":
            result = info_str
        result = result + "\n" +info_str
    return result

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

    