import os
import shutil

from copystatic import copy_static
from gencontent import generate_pages_recursive

source_dir = "./static/"
destination_dir = "./public/"

def main():
    abs_src_dir = os.path.abspath(source_dir)
    abs_dst_dir = os.path.abspath(destination_dir)
    if not os.path.exists(abs_src_dir):
        raise ValueError("Error: source directory does not exist")
    if os.path.exists(abs_dst_dir):
        shutil.rmtree(abs_dst_dir)
    print(os.mkdir(abs_dst_dir))
    copy_static(abs_src_dir, abs_dst_dir)
    generate_pages_recursive("./content/", "template.html", "./public/")
main()
