import unittest

from textnode import TextType, TextNode
from inline_markdown import (
    split_nodes_delimiter,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)

class TestInlineMarkdown(unittest.TestCase):
    def test_delimiter_bold(self):
        nodes = [TextNode("This **is** a paragraph", TextType.TEXT)]
        self.assertEqual(split_nodes_delimiter(nodes, "**", TextType.BOLD), [TextNode("This ", TextType.TEXT), TextNode("is", TextType.BOLD), TextNode(" a paragraph", TextType.TEXT)])

    def test_delimiter_italic(self):
        nodes = [TextNode("This _is_ a paragraph", TextType.TEXT)]
        self.assertEqual(split_nodes_delimiter(nodes, "_", TextType.ITALIC), [TextNode("This ", TextType.TEXT), TextNode("is", TextType.ITALIC), TextNode(" a paragraph", TextType.TEXT)])

    def test_delimiter_code(self):
        nodes = [TextNode("This `is` a paragraph", TextType.TEXT)]
        self.assertEqual(split_nodes_delimiter(nodes, "`", TextType.ITALIC), [TextNode("This ", TextType.TEXT), TextNode("is", TextType.ITALIC), TextNode(" a paragraph", TextType.TEXT)])

    def test_different_delimiters(self):
        nodes = [TextNode("This _is_ a **paragraph**", TextType.TEXT)]
        transformed_nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        transformed_nodes2 = split_nodes_delimiter(transformed_nodes, "**", TextType.BOLD)
        self.assertEqual(transformed_nodes2, [TextNode("This ", TextType.TEXT), TextNode("is", TextType.ITALIC), TextNode(" a ", TextType.TEXT), TextNode("paragraph", TextType.BOLD)])

    def test_incomplete_delimiter(self):
        nodes = [TextNode("This `is a paragraph", TextType.TEXT)]
        with self.assertRaises(Exception):
            split_nodes_delimiter(nodes, "`", TextType.ITALIC)

    def test_no_delimiter(self):
        nodes = [TextNode("This is a paragraph", TextType.TEXT)]
        self.assertEqual(split_nodes_delimiter(nodes, "_", TextType.ITALIC), [TextNode("This is a paragraph", TextType.TEXT)])

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_multiple_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and ![image](https://i.imgur.com/klhtTJZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("image", "https://i.imgur.com/klhtTJZ.png")], matches)

    def test_extract_markdown_images_plain_text(self):
        matches = extract_markdown_images("This is text")
        self.assertListEqual([], matches)

    def test_extract_markdown_link(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)",
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_markdown_multiple_images(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to google](https://www.google.com)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to google", "https://www.google.com")], matches)

    def test_extract_markdown_link_plain_text(self):
        matches = extract_markdown_links("This is text")
        self.assertListEqual([], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_images2(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_images3(self):
        node = TextNode(
            "",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual([TextNode("", TextType.TEXT, None)], new_nodes,)

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to google](https://www.google.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to google", TextType.LINK, "https://www.google.com"),
            ],
            new_nodes,
        )

    def test_split_links2(self):
        node = TextNode(
            "[to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_links3(self):
        node = TextNode(
            "",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual([TextNode("", TextType.TEXT)], new_nodes,)

    def test_text_to_textnodes(self):
        text = "**This** is _text_ with a `link` [to boot dev](https://www.boot.dev) and an ![image](https://i.imgur.com/zjjcJKZ.png)"
        new_nodes = text_to_textnodes(text)
        self.assertListEqual([
            TextNode("This", TextType.BOLD),
            TextNode(" is ", TextType.TEXT),
            TextNode("text", TextType.ITALIC),
            TextNode(" with a ", TextType.TEXT),
            TextNode("link", TextType.CODE),
            TextNode(" ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
        ], new_nodes,)
