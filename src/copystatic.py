import os
import shutil

def copy_static(source_dir: str, destination_dir: str)-> None:
    for item in os.listdir(source_dir):
        item_path = os.path.join(source_dir, item)
        if os.path.isdir(item_path):
            copy_path = os.path.join(destination_dir, item)
            print(os.mkdir(copy_path))
            copy_static(item_path, copy_path)
        else:
            print(shutil.copy(item_path, destination_dir))
