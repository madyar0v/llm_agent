import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes specified content into the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to write content into, relative to the working directory. If not provided, will throw an error.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the file. If not provided, overwrites existing file with nothing or creates new empty file.",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        full_path = os.path.abspath(
            os.path.join(os.path.abspath(working_directory), file_path)
        )
    except Exception as e:
        return f"Error: {e}"

    try:
        if not full_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: {e}"

    try:
        with open(full_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
