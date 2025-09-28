import os
import sys
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    working_directory = os.path.abspath(working_directory)
    full_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if os.path.commonpath([working_directory, full_file_path]) != working_directory:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not full_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        process = subprocess.run(
            [sys.executable, full_file_path] + args,
            cwd=working_directory, 
            timeout=30, 
            capture_output=True, 
            text=True
        )

        if not process.stdout:
            return "No output produced."
        
        if process.returncode != 0:
            return f"STDOUT:{process.stdout}\nSTDERR: {process.stderr}\nProcess exited with code {process.returncode}"
        
        return f"STDOUT:{process.stdout}\nSTDERR: {process.stderr}"

    except Exception as e:
        return f"Error: executing Python file: {e}"