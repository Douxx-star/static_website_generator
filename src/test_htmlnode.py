import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode("p", "This is a paragraph", None, None)
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html2(self):
        children = [HTMLNode("h1", "This is a header", None, None)]
        node = HTMLNode("p", "This is a paragraph", children, {"href": "www.google.com", "play": "_next"})
        self.assertEqual(node.props_to_html(), ' href="www.google.com" play="_next"')

    def test_repr(self):
        node = HTMLNode("p", "This is a paragraph", None, {"url": "www.google.com"})
        self.assertEqual(node.__repr__(), "HTMLNode(p, This is a paragraph, None, {'url': 'www.google.com'})")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_repr(self):
        node = LeafNode("h1", "The Spartan Diarchy", {"href": "www.historybook.com", "words": "30000"})
        self.assertEqual(node.__repr__(), "LeafNode(h1, The Spartan Diarchy, {'href': 'www.historybook.com', 'words': '30000'})")

    def test_leaf_props_to_html(self):
        node = LeafNode("p", "This is a paragraph", {"href": "www.google.com", "play": "_next"})
        self.assertEqual(node.props_to_html(), ' href="www.google.com" play="_next"')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_children2(self):
        children = [
            LeafNode("span", "child"),
            LeafNode("p", "sibling1"),
            LeafNode("p", "sibling2")
        ]
        parent_node = ParentNode("div", children)
        self.assertEqual(parent_node.to_html(), "<div><span>child</span><p>sibling1</p><p>sibling2</p></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_to_html_with_no_tag(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()

if __name__ == "__main__":
    unittest.main()
