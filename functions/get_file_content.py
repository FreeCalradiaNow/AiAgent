import os
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
	try:
		working_dir_abs = os.path.abspath(working_directory)
		file_path_abs = os.path.abspath(os.path.join(working_dir_abs, file_path))
		is_file_path_inside_working_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
		if is_file_path_inside_working_dir is not True:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		if os.path.isfile(file_path_abs) is not True:
			return f'Error: File not found or is not a regular file: "{file_path}"'
		with open(file_path_abs, "r") as f:
			file_content_string = f.read(MAX_CHARS)
			if f.read(1):
				file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
			return file_content_string
	except Exception as e:
		return f'Error: {e}'
