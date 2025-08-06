import os
from google.genai import types


def get_files_info(working_directory, directory=None):
    full_path = os.path.abspath(os.path.join(working_directory, directory)) if directory else os.path.abspath(working_directory)

    try:
        if directory:
            curr = os.path.abspath(working_directory)
            dirs = os.listdir(curr)
            if directory not in dirs and directory != ".":
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            if not os.path.isdir(full_path):
                return f'Error: "{directory}" is not a directory'

        contents = os.listdir(full_path)
        contents_stringyfied = ""
        for content in contents:
            curr_content = os.path.join(full_path, content)
            contents_stringyfied += f"- {content}: file_size={os.path.getsize(curr_content)} bytes, is_dir={os.path.isdir(curr_content)}" + "\n"

    except Exception as e:
        return f"Error: {str(e)}"
    
    return contents_stringyfied[:-1]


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


if __name__ == "__main__":
    curr = get_files_info("calculator", "../")
    test = """- get_files_info.py: file_size=1071 bytes, is_dir=False\n- README.md: file_size=8 bytes, is_dir=False\n- src: file_size=4096 bytes, is_dir=True"""
    print(curr)
