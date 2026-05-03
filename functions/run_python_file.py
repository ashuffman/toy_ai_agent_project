import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    # validation and control steps:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    file_type = file_path[-2:]
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_type == "py":
        return f'Error: "{file_path}" is not a Python file'

    try:
        # building command to run subprocess
        command = ["python", target_file]
        if not args == None:
            command.extend(args)

        # running constructed command
        result = subprocess.run(
            command,
            capture_output=True,
            timeout=30,
            text=True,
            check=True
            )

        # constructing output string
        output_components = []   
        
        if result.returncode != 0:
            output_components.append(f'Process exited with code {result.returncode}')
        
        if result.stdout == None and result.stderr == None:
            output_components.append(f'No output produced')
        else:
            if result.stdout != None:
                output_components.append(f'STDOUT: {result.stdout}')
            if result.stderr != None:
                output_components.append(f'STDERR: {result.stderr}')
        
        return " ".join(output_components)
    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs specified python file and returns STDOUT or STDERR as appropriate",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path from the working directory to the taget file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="(optional)Parameters accepted by the target function"
            ),
        },
        required=["file_path", "args"]
    ),
)
    


    