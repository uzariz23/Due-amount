import shutil
import os

source_path = 'source_file.txt'

destination_path = 'destination_folder/pasted_file.txt'

os.makedirs(os.path.dirname(destination_path), exist_ok=True)

try:
    shutil.copy(source_path, destination_path)
    print(f"Successfully copied '{source_path}' to '{destination_path}'")
except FileNotFoundError:
    print(f"Error: The source file '{source_path}' was not found.")
except PermissionError:
    print(f"Error: Permission denied. Check file permissions.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")