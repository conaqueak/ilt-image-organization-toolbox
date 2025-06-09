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


def formatting_images_suffix(path):
    total_files = sum(len(files) for _, _, files in os.walk(path) if files)
    progress_bar = tqdm(total=total_files, desc="正在规范化文件后缀", unit="image")

    for root, _, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)

            if os.path.isfile(file_path):
                new_file_name = os.path.splitext(file)[0] + os.path.splitext(file)[1].lower()
                os.rename(file_path, os.path.join(root, new_file_name))

            progress_bar.update(1)  # Update progress bar

    # Close tqdm instance
    progress_bar.close()


if __name__ == "__main__":
    source_folder_path = os.path.join(os.getcwd(), 'source')
    clone_folder_path = os.path.join(os.getcwd(), 'clone')
    output_folder_path = os.path.join(os.getcwd(), 'output')
    image_file_suffix = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')

    # 重置克隆目录与输出目录，并复制原目录至克隆目录
    prepare_folders(source_folder_path, clone_folder_path, output_folder_path)

    # 格式化图像文件后缀
    formatting_images_suffix(clone_folder_path)