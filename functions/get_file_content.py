import os
MAX_CHARS = 10000
schema_get_file_content= {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Get file content if it exists up to MAX_CHARS",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to file to get file content from (capped to MAX_CHARS)",
                },
            },
        },
    },
}
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        
        abs_working_dir = os.path.abspath(working_directory)       
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if not os.path.exists(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        content = ''
        with open(target_file,'r') as f:
            chars = f.read(MAX_CHARS)
            if f.read(1):
                chars += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return chars
    except Exception as e:
        return f'Error: {e}'
        