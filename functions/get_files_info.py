import os

# Without this restriction, the LLM might run amok anywhere on the machine, reading sensitive files or overwriting important data. This is a very important step thats to bake into every function the LLM can call.


def get_files_info(working_directory, directory="."):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
		valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
		if valid_target_dir is False:
			return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
		if os.path.isdir(target_dir) is not True:
			return (f'Error: "{directory}" is not a directory')
		else:
			content_of_target_dir = os.listdir(target_dir)
			result_list= []
			for item in content_of_target_dir:
				item_path = os.path.join(target_dir, item)
				name = item
				file_size = os.path.getsize(item_path)
				is_dir = os.path.isdir(item_path)
				result_list.append((f'- {name}: file_size={file_size} bytes, is_dir={is_dir}'))
			return "\n".join(result_list)
			# return (f'Success: "{directory}" is within the working directory')
	except Exception as e:
		return f'Error: {e}'
