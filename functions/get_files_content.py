import os
from google.genai import types
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if os.path.getsize(full_path) > MAX_CHARS:
                file_content_string += (
                    f'[...File "{file_path}" truncated at 10000 characters]'
                )
        return file_content_string

    except Exception as e:
        return f'Error reading file "{file_path}": "{e}"'
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Gets file's content in the specified directory and truncates characters if total characters exceeds the {MAX_CHARS} threshold, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file, relative to the working directory. Throws an error if the file is not found or is not a regular file.",
            ),
        },
        required=["file_path"],
    ),
)


if __name__ == "__main__":
    print(get_file_content("calculator", "lorem.txt"))