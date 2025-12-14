import os
from sys import path
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            )
        },
    ),
)


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
    if not os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        dir_items = os.listdir(target_dir)
        dir_info_text = ""
        for item in dir_items:
            item_path = os.path.join(target_dir, item)
            item_info_text = f"- {item}: file_size={item_path} bytes, is_dir={os.path.isdir(item_path)}\n"
            dir_info_text += item_info_text
        return dir_info_text
    except Exception as e:
        return f"Error: {e}"
