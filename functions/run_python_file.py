from google.genai import types
import subprocess
import os

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=("Executes a given python file relative to the working directory, "
                "with an optional list of arguments to be passed to the file"),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Optional list of arguments to be passed to the python file",
            ),
        },
    ),
)




def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath((working_dir_abs, target_file)) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory.'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file.'
        if file_path[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', target_file]
        if args is not None:
            command.extend(args)

        print('command = ', command)
        
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True,
                                text=True, timeout=30)

        return_code_str = ""
        if result.returncode != 0:
            returncode_str = f"Process exited with code {result.returncode}\n"
        if len(result.stdout) == 0 and len(result.stderr) == 0:
            output_str = "No output produced"
        else:
            output_str = f"STDOUT:{result.stdout}\nSTDERR:{result.stderr}"

        return return_code_str + output_str

    except Exception as e:
        return f"Error: executing Python file: {e}" 

