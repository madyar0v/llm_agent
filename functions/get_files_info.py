import os


def return_result(directory, result_str):
    if directory == ".":
        directory = "current"
    else:
        directory = "'" + directory + "'"
    return f"Result for {directory} directory:\n{result_str}"


def get_files_info(working_directory, directory="."):
    result_str = ""
    try:
        full_path = os.path.abspath(
            os.path.join(os.path.abspath(working_directory), directory)
        )
    except Exception as e:
        return return_result(directory, f"  Error: {e}")

    try:
        startswith = full_path.startswith(os.path.abspath(working_directory))
        if not startswith:
            return return_result(
                directory,
                f"  Error: Cannot list '{directory}' as it is outside the permitted working directory",
            )
    except Exception as e:
        return return_result(directory, f"  Error: {e}")

    if not os.path.isdir(full_path):
        return return_result(directory, f"  Error: '{directory}' is not a directory")

    dir_contents = os.listdir(full_path)
    try:
        for item in dir_contents:
            item_path = os.path.join(full_path, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            result_str += f"  - {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
    except Exception as e:
        return return_result(directory, f"  Error: {e}")

    return return_result(directory, result_str)
