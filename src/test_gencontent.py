import unittest
from gencontent import extract_title

class TestGenContent(unittest.TestCase):
    def test_extract_title_h1(self):
        markdown = "# The Spartan Kingdom"
        title = extract_title(markdown)
        self.assertEqual("The Spartan Kingdom", title)

    def test_extract_title_h2(self):
        markdown = "## The Spartan Kingdom"
        with self.assertRaises(Exception):
            title = extract_title(markdown)

    def test_extract_title_no_header(self):
        markdown = "The Spartan Kingdom"
        with self.assertRaises(Exception):
            title = extract_title(markdown)
