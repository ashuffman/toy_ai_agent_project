import config
import os
import io
from google.genai import types

def write_file(working_directory, file_path, content):

    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    os.makedirs(os.path.dirname(target_file), 0o777, True)

    try:
        with open(target_file, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{target_file}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'
        
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file and returns string describing the number of characters written or any returned error messages as appropriate",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path from working directory to the target file",
            ), 
            "content": types.Schema(
                type=types.Type.STRING,
                description="Characters to be written to the target file",
            )
        },
        required=["file_path", "content"]
    ),
)     