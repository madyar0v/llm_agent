import os

from google.genai import types

from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets file contents in the specified file path, truncated to 10000 characters, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to get contents from, relative to the working directory. If not provided, will throw an error.",
            ),
        },
    ),
)


def read_file(file_path):
    try:
        with open(file_path, "r") as f:
            contents = f.read()
            if len(contents) > MAX_CHARS:
                file_content_string = (
                    contents[:MAX_CHARS]
                    + f'[...File "{file_path}" truncated at 10000 characters]'
                )
            else:
                file_content_string = contents
    except Exception as e:
        return f"Error: {e}"

    return file_content_string


def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.abspath(
            os.path.join(os.path.abspath(working_directory), file_path)
        )
    except Exception as e:
        return f"Error: {e}"

    try:
        startswith = full_path.startswith(os.path.abspath(working_directory))
        if not startswith:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: {e}"

    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    return read_file(full_path)
