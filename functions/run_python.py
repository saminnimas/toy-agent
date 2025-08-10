import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(abs_working_dir):
        return f'Error: expected stdout to contain Cannot execute "{file_path}" as it is outside'
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    

    try:
        result = subprocess.run(
            ['python', full_path],
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            check=True,
            timeout=30
        )

        output_shown = False

        if result.stdout:
            print(f"STDOUT:\n{result.stdout.strip()}")
            output_shown = True

        if result.stderr:
            print(f"STDERR:\n{result.stderr.strip()}")
            output_shown = True

        if not output_shown:
            return "No output produced."

    except subprocess.CalledProcessError as e:
        return f"Process exited with code {e.returncode}"

    except subprocess.TimeoutExpired as e:
        return f"Process timed out after {e.timeout} seconds"
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in the specified working directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory. Throws an error if the file is not found or is not a Python file.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)
    

if __name__ == "__main__":
    print(run_python_file("calculator", "../main.py"))