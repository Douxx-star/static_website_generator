import os
import sys
import shutil

from copystatic import copy_static
from gencontent import generate_pages_recursive

dir_path_static = "./static/"
dir_path_public = "./docs/"
dir_path_content = "./content"
template_path = "./template.html"
default_basepath = "/"


def main():
    basepath = default_basepath
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    abs_src_dir = os.path.abspath(dir_path_static)
    abs_dst_dir = os.path.abspath(dir_path_public)
    if not os.path.exists(abs_src_dir):
        raise ValueError("Error: source directory does not exist")
    if os.path.exists(abs_dst_dir):
        shutil.rmtree(abs_dst_dir)
    print(os.mkdir(abs_dst_dir))
    copy_static(abs_src_dir, abs_dst_dir)
    generate_pages_recursive(dir_path_content, template_path, dir_path_public, basepath)
main()
