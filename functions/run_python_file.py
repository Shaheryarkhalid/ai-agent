import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the given file, and returns the result and errors.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file_path of the file to run, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of additional arguments to pass to the run command. ",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir_path = os.path.abspath(working_directory)
    abs_file_path = os.path.normpath(os.path.join(abs_working_dir_path, file_path))
    if (
        os.path.commonpath([abs_working_dir_path, abs_file_path])
        != abs_working_dir_path
    ):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found'
    if not abs_file_path.split(".")[-1] == "py":
        return f'Error: "{file_path}" is not a Python file.'

    try:
        result = subprocess.run(args=["python", abs_file_path, *args], timeout=30)

        result_string = f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}\n"
        if result.returncode != 0:
            result_string += "Process exited with code {result.returncode}"
        if result == "":
            return "No output produced"
        return result_string
    except Exception as e:
        return f"Error: executing Python file: {e}"
