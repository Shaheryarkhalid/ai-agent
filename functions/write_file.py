import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes given content to the mentioned file_path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file_path of the file in which to write the given content to, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    abs_working_dir_path = os.path.abspath(working_directory)
    abs_file_path = os.path.join(abs_working_dir_path, file_path)
    if (
        os.path.commonpath([abs_working_dir_path, abs_file_path])
        != abs_working_dir_path
    ):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
