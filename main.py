import os
import shutil
import hashlib
from collections import defaultdict
from tqdm import tqdm


def prepare_folders(source_path, clone_path, output_path):
    if os.path.exists(clone_path):
        shutil.rmtree(clone_path)

    if os.path.exists(output_path):
        shutil.rmtree(output_path)

    shutil.copytree(source_path, clone_path)
    os.makedirs(output_path)


if __name__ == "__main__":
    source_folder_path = os.path.join(os.getcwd(), 'source')
    clone_folder_path = os.path.join(os.getcwd(), 'clone')
    output_folder_path = os.path.join(os.getcwd(), 'output')
    image_file_suffix = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')

    # 重置克隆目录与输出目录，并复制原目录至克隆目录
    prepare_folders(source_folder_path, clone_folder_path, output_folder_path)