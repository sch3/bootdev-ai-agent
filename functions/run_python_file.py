import subprocess
import os
schema_run_python_file= {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "run python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to python file to run",
                },
                "args": {
                    "type": "list[str]",
                    "description": "list of args to pass to python script. default None",
                },
            },
        },
    },
}
def run_python_file(
    
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)       
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args and len(args)>0:
            command.extend(args)
        #subprocess.Popen(target_file)
        print(command)
        result = subprocess.run(command,text=True,timeout=30,capture_output = True)
        print(result)
        content = ''
        if result.returncode!=0:
            content+=f'Process exited with code {result.returncode}.'
        if not result.stderr and not result.stdout:
            content+="No output produced"
        if result.stdout and len(result.stdout)>0:
            content+="STDOUT:"+result.stdout
        if result.stderr and len(result.stderr)>0:
            content+="STDERR:"+result.stderr
        return content
    except Exception as e:
        return f'Error: {e}'



    


