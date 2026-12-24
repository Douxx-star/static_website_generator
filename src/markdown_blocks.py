from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextType, TextNode, text_node_to_html_node
from inline_markdown import text_to_textnodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered list"
    OLIST = "ordered list"

def markdown_to_blocks(markdown: str) -> list[str]:
    split_markdown = markdown.split("\n\n")
    blocks = []
    for block in split_markdown:
        if block == "":
            continue
        blocks.append(block.strip())
    return blocks

def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE
    if block.startswith((">", "> ")):
        for line in lines:
            if not line.startswith((">", "> ")):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.ULIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f'{i}. '):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.OLIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)
    return ParentNode("div", children)

def block_to_html_node(block: str) -> ParentNode:
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.ULIST:
        return ulist_to_html_node(block)
    if block_type == BlockType.OLIST:
        return olist_to_html_node(block)
    raise ValueError("Error: invalid Block Type")

def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    children = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)
    return children

def paragraph_to_html_node(block: str) -> ParentNode:
    paragraph = " ".join(block.split("\n"))
    children = text_to_children(paragraph)
    return ParentNode("p", children)

def heading_to_html_node(block: str) -> ParentNode:
    count = 0
    for char in block:
        if char == "#":
            count += 1
        else:
            break
    if count + 1 >= len(block):
        raise ValueError("Error: invalid heading level")
    text = block[count + 1:]
    children = text_to_children(text)
    return ParentNode(f"h{count}", children)

def quote_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    filtered_lines = []
    for line in lines:
        filtered_lines.append(line.lstrip(">").lstrip())
    text = " ".join(filtered_lines)
    children = text_to_children(text)
    return ParentNode("blockquote", children)

def code_to_html_node(block: str) -> ParentNode:
    text = block[4:-3]
    raw_text_node = TextNode(text, TextType.TEXT)
    child = text_node_to_html_node(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode("pre", [code])

def ulist_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    html_lines = []
    for line in lines:
        text = line[2: ]
        children = text_to_children(text)
        html_lines.append(ParentNode("li", children))
    return ParentNode("ul", html_lines)

def olist_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    html_lines = []
    for line in lines:
        line_parts = line.split(" ", 1)
        text = line_parts[1]
        children = text_to_children(text)
        html_lines.append(ParentNode("li", children))
    return ParentNode("ol", html_lines)
