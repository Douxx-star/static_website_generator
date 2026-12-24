import os

from markdown_blocks import markdown_to_html_node
from htmlnode import HTMLNode, ParentNode, LeafNode

def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return markdown[2:].strip()
    raise Exception("Error: no title found")

def generate_page(
    from_path: str,
    template_path: str,
    dest_path: str,
    basepath: str,
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        markdown = f.read()
    with open(template_path, "r") as f:
        template = f.read()
    html_content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html_content)
    template = template.replace('href="/', f'href="{basepath}')
    full_html = template.replace('src="/', f'src="{basepath}')
    dest_dir = os.path.dirname(dest_path)
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
    with open(dest_path, "w") as f:
        html_page = f.write(full_html)

def generate_pages_recursive(
    dir_path_content: str,
    template_path: str,
    dest_dir_path: str,
    basepath: str,
) -> None:
    for item in os.listdir(dir_path_content):
        item_path = os.path.join(dir_path_content, item)
        if os.path.isfile(item_path) and item_path.endswith(".md"):
            new_item_name = item[:-3] + ".html"
            dest_path = os.path.join(dest_dir_path, new_item_name)
            generate_page(item_path, template_path, dest_path, basepath)
        else:
            dest_path = os.path.join(dest_dir_path, item)
            os.mkdir(dest_path)
            generate_pages_recursive(item_path, template_path, dest_path, basepath)
