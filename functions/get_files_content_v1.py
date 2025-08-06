import os
# from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    file_path_splited = file_path.split("/")
    # print(file_path_splited)
    full_path = os.path.abspath(os.path.join(working_directory, file_path)) if file_path else os.path.abspath(working_directory)
    # print(f"Full path: {full_path}")

    try:
        curr = os.path.abspath(working_directory)
        if len(file_path_splited) > 1:
            if '' in file_path_splited:
                file_path_splited.remove('')
            curr = os.path.abspath(os.path.join(working_directory, *file_path_splited[:-1]))
            file_path = file_path_splited[-1]    
        dirs = os.listdir(curr)
        # print(dirs)
        if file_path not in dirs and file_path != ".":
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'


        with open(full_path, "r") as f:
            full_content = f.read()

        with open(full_path, "r") as f:
            MAX_CHARS = 10000
            file_content_string = f.read(MAX_CHARS)

            if len(full_content) > MAX_CHARS:
                file_content_string += f'...File "{file_path}" truncated at 10000 characters'

    except Exception as e:
        return f"Error: {str(e)}"
    
    return file_content_string


if __name__ == "__main__":
    print(get_file_content("calculator", "lorem.txt"))