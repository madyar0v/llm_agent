import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file in the specified path with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to run, relative to the working directory. If not provided, will throw an error.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments for the python program. If not provided, defaults to empty list.",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.abspath(
            os.path.join(os.path.abspath(working_directory), file_path)
        )
    except Exception as e:
        return f"Error: {e}"

    try:
        if not full_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: {e}"

    try:
        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'
    except Exception as e:
        return f"Error: {e}"

    try:
        if not file_path[-3:] == ".py":
            return f'Error: "{file_path}" is not a Python file.'
    except Exception as e:
        return f"Error: {e}"

    cmd = ["python", full_path]
    if args:
        for arg in args:
            cmd.append(f"{arg}")

    try:
        completed_process = subprocess.run(
            args=cmd, capture_output=True, timeout=30, check=True
        )
        if not completed_process.stdout and not completed_process.stderr:
            return "No output produced"
        return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
    except subprocess.CalledProcessError as e:
        return f"Process exited with code {e.returncode}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
