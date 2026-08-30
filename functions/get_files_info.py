import os
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
def get_files_info(working_directory: str, directory: str = ".",**kwargs) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)       
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return
        if not os.path.isdir(target_dir):
            print(f'Error: "{directory}" is not a directory')
            return
        print(f'Success: "{directory}" is within the working directory')
        print(f'Result for {directory} directory')   
        for f in os.listdir(target_dir):
            filepath = os.path.join(target_dir,f)  
            filesize = os.path.getsize(filepath)
            isdir = os.path.isdir(filepath)
            print(f'- {f}: file_size={filesize} bytes, is_dir={isdir}' )
    except Exception as e:
        print(f"Error: {e}")

'''


def get_files_info(working_directory: str, directory: str = ".") -> str:
    if os.path.isdir(directory):
        print(f'Error: "{directory}" is not a directory')

    working_dir_abs= os.path.abspath(working_directory) 
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir:
        print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    else:
        print(f'Success: "{directory}" is within the working directory')
        for f in os.listdir(directory):
            try:
                filepath = os.path.join(directory,f)  
                filesize = os.path.getsize(filepath)
                isdir = os.path.isdir(filepath)
                print(f'- {f}: file_size={filesize} bytes, is_dir={isdir}' )
            except Exception as e:
               print("Error: ",e)

'''

