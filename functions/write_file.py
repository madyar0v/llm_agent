import os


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
        if not os.path.exists(full_path):
            with open(full_path, "w") as f:
                f.write()
    except Exception as e:
        return f"Error: {e}"

    try:
        if os.path.exists(full_path):
            with open(full_path, "w") as f:
                f.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
