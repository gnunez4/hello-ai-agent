import os

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        if not valid_target_dir:
            return f'\tError: Cannot list "{directory}" as it is outside the permitted working directory\n'
        if not os.path.isdir(target_dir):
            return f'\tError: "{directory}" is not a directory\n'
        
        report = ''

        for file in os.listdir(target_dir):
            path = os.path.join(target_dir, file)
            report += f'\t- {file}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}\n'

        return report
    except Exception as e:
        return f'Error: {e}'
