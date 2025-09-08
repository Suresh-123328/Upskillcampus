import os
import shutil
from .file_types import FILE_TYPES

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print(f"Error: Path '{folder_path}' does not exist.")
        return

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            moved = False
            for category, extensions in FILE_TYPES.items():
                if filename.lower().endswith(tuple(extensions)):
                    category_path = os.path.join(folder_path, category)
                    os.makedirs(category_path, exist_ok=True)
                    shutil.move(file_path, os.path.join(category_path, filename))
                    moved = True
                    break

            if not moved:
                others_path = os.path.join(folder_path, "Others")
                os.makedirs(others_path, exist_ok=True)
                shutil.move(file_path, os.path.join(others_path, filename))

    print(f"✅ Files in '{folder_path}' organized successfully.")
