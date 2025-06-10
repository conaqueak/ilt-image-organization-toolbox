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


def collect_images_hash_and_path(path, images_type):
    """
    Find duplicate images in the given path.
    """
    # Create a dictionary to store image hashes
    image_hashes = defaultdict(list)

    # Get total number of files to track progress
    total_files = sum(len(files) for _, _, files in os.walk(path) if files)

    # Create tqdm instance to track progress
    progress_bar = tqdm(total=total_files, desc="正在统计图像文件哈希值", unit="image")

    # Iterate through all files in the directory
    for root, _, files in os.walk(path):
        for file in files:
            # Check if the file is an image
            if file.lower().endswith(images_type):
                file_path = os.path.join(root, file)

                # Calculate hash of the image
                with open(file_path, 'rb') as f:
                    image_hash = hashlib.md5(f.read()).hexdigest()

                # Append file path to dictionary using hash as key
                image_hashes[image_hash].append(file_path)

            progress_bar.update(1)  # Update progress bar

    # Close tqdm instance
    progress_bar.close()

    # Return dictionary of image hashes
    return image_hashes


def check_and_remove_duplicate_images(image_hashes):
    """
    Remove duplicate images, keeping only the latest one.
    """
    # Variable to count total images removed
    total_images_removed = 0

    # Iterate through each hash
    for image_hash, files in tqdm(image_hashes.items(), desc="正在寻找并处理重复的图像", unit="hash"):
        # If more than one file exists for the hash
        if len(files) > 1:
            # Sort files based on modification time in reverse order
            files.sort(key=lambda x: os.path.getmtime(x), reverse=True)

            # Keep the latest file
            files_to_remove = files[1:]

            # Remove the duplicate files
            for file_to_remove in files_to_remove:
                os.remove(file_to_remove)
                total_images_removed += 1

    # Print total images removed if any
    if total_images_removed > 0:
        print(f"已成功删除 {total_images_removed} 张重复的图像文件。")
    else:
        print("没有发现重复的图像文件。")


def sort_images_order_and_name(source_dir, dest_dir, images_type):
    image_count = 0
    image_files = []

    # 遍历源目录及其子目录
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            # 获取文件的完整路径
            file_path = os.path.join(root, file)
            # 检查文件是否为图像文件
            if file.lower().endswith(images_type):
                # 添加图像文件到列表
                image_files.append((file_path, os.path.getmtime(file_path)))
                image_count += 1

    # 根据修改时间递增排序图像文件列表
    image_files.sort(key=lambda x: x[1])

    # 复制图像文件到目标目录并重命名
    for i, (file_path, _) in enumerate(image_files):
        # 获取文件名和扩展名
        filename, ext = os.path.splitext(os.path.basename(file_path))
        # 新文件名
        new_name = f"IMAGE_{i + 1}{ext}"
        # 目标文件路径
        dest_file_path = os.path.join(dest_dir, new_name)
        # 复制并重命名文件
        shutil.copy2(file_path, dest_file_path)

    print(f"已成功整理 {image_count} 张图像文件的排序与名称。")


if __name__ == "__main__":
    source_folder_path = os.path.join(os.getcwd(), 'source')
    clone_folder_path = os.path.join(os.getcwd(), 'clone')
    output_folder_path = os.path.join(os.getcwd(), 'output')
    image_file_suffix = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')

    # 重置克隆目录与输出目录，并复制原目录至克隆目录
    prepare_folders(source_folder_path, clone_folder_path, output_folder_path)

    # 格式化图像文件后缀
    formatting_images_suffix(clone_folder_path)

    # 收集图像文件哈希值与路径
    image_hashes_dictionary = collect_images_hash_and_path(clone_folder_path, image_file_suffix)

    # 检查并删除重复的图像文件
    check_and_remove_duplicate_images(image_hashes_dictionary)

    # 整理图像文件的排序与名称
    sort_images_order_and_name(clone_folder_path, output_folder_path, image_file_suffix)