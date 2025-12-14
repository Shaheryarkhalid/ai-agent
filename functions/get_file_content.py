import os

from google.genai import types
from config import FILEREADLIMIT


schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists content of a file in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file_path of the file to list content from, relative to the working directory. If not provided, lists files in the working directory itself.",
            )
        },
    ),
)


def get_file_content(working_directory, file_path):
    abs_working_dir_path = os.path.abspath(working_directory)
    abs_file_path = os.path.join(abs_working_dir_path, file_path)
    if (
        os.path.commonpath([abs_working_dir_path, abs_file_path])
        != abs_working_dir_path
    ):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(abs_file_path) as f:
            text = f.read(FILEREADLIMIT)
            if len(list(text)) == FILEREADLIMIT:
                return (
                    text
                    + f'[...File "{file_path}" truncated at {FILEREADLIMIT} characters]'
                )
            else:
                return text
    except Exception as e:
        return f"Error: {e}"
