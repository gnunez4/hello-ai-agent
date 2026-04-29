import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_path = os.path.commonpath([working_directory_abs, target_path]) == working_directory_abs

        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]

        if args:
            command.extend(args)

        python_process = subprocess.run(command, cwd=working_directory_abs, capture_output=True, text=True, timeout=30)

        result = ''

        if python_process.returncode != 0:
            result += f'Process exited with code {python_process.returncode}\n'
        if python_process.stdout == '' and python_process.stderr == '':
            result += f'No output produced\n'
        else:
            result += f'STDOUT: {python_process.stdout}\nSTDERR: {python_process.stderr}'

        return result
    except Exception as e:
        return f'Error: executing Python file: {e}'
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in a specified directory relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the python file to run."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument to pass to the python file."
                )
            )
        },
        required=["file_path"]
    )
)