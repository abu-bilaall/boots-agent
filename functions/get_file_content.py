import os

from functions.config import MAX_CHARS

def get_file_content(working_directory, file_path):
    working_directory = os.path.abspath(working_directory)
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if os.path.commonpath([working_directory, full_file_path]) != working_directory:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(full_file_path, "r") as f:
            contents = f.read(MAX_CHARS)
            if len(f.read()) > MAX_CHARS:
                contents += f'\n\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return contents
    except Exception as e:
        print(f"Error: {e}")
