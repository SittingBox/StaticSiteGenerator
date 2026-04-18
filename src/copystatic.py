import os
import shutil

def copystatic(source, destination):
    if not os.path.exists(destination):
        os.mkdir(destination)
    for item in os.listdir(source):
        from_path = os.path.join(source, item)
        to_path = os.path.join(destination, item)
        if os.path.isdir(from_path):
            copystatic(from_path, to_path)
        else:
            shutil.copy(from_path, to_path)