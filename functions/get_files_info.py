import os

from google.genai import types

def get_files_info(working_directory, directory="."):
    working_directory = os.path.abspath(working_directory)
    full_dir_path = os.path.abspath(os.path.join(working_directory, directory))

    if os.path.commonpath([working_directory, full_dir_path]) != working_directory:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_dir_path):
        return f'Error: "{directory}" is not a directory'
    
    dir_contents = os.listdir(full_dir_path)
    contents_info = {}
    for content in dir_contents:
        contents_info[content] = {}
        contents_info[content]["file_size"] = os.path.getsize(os.path.join(full_dir_path, content))
        contents_info[content]["is_dir"] = os.path.isdir(os.path.abspath(os.path.join(full_dir_path, content)))
    
    oneliners = []
    for content, info in contents_info.items():
        oneliners.append(f"- {content}: file_size={info["file_size"]} bytes, is_dir={info["is_dir"]}")

    return (f"Result for current directory:\n" + "\n".join(oneliners)) if directory == "." else (f"Result for '{directory}' directory:\n" + "\n".join(oneliners))

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)